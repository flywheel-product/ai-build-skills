#!/usr/bin/env node
// migrate-storage.mjs — copy every object out of Supabase Storage buckets onto
// disk (the Railway Volume, or a local dir to rsync/upload), preserving
// <bucket>/<path>, and emit a JSON map of old public URL → new relative path so
// the DB URL rewrite (see the guide) is a mechanical UPDATE.
//
// Works for PUBLIC buckets via the public URL (no key needed) and for private
// buckets via the service_role key (never commit it; pass it in env for the run).
//
// Usage:
//   SUPABASE_URL=https://<ref>.supabase.co [SUPABASE_SERVICE_ROLE=...] \
//   node migrate-storage.mjs --buckets avatars,logos --out /data/uploads --map storage-map.json
//   Re-runnable: existing files are skipped unless --force.
import { mkdirSync, existsSync, writeFileSync, createWriteStream } from 'node:fs';
import { dirname, join } from 'node:path';
import { pipeline } from 'node:stream/promises';
import { Readable } from 'node:stream';

const argv = process.argv.slice(2);
const flag = n => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : null; };
const base = process.env.SUPABASE_URL; if (!base) { console.error('SUPABASE_URL required'); process.exit(2); }
const key = process.env.SUPABASE_SERVICE_ROLE || process.env.SUPABASE_ANON_KEY;
const buckets = (flag('--buckets') || '').split(',').filter(Boolean); if (!buckets.length) { console.error('--buckets a,b required'); process.exit(2); }
const out = flag('--out') || './uploads';
const mapPath = flag('--map') || 'storage-map.json';
const force = argv.includes('--force');
const headers = key ? { apikey: key, Authorization: `Bearer ${key}` } : {};

async function listAll(bucket, prefix = '') {
  // POST /storage/v1/object/list/<bucket> pages through folders; recurse into "folders" (entries with no id)
  const items = [];
  let offset = 0;
  for (;;) {
    const r = await fetch(`${base}/storage/v1/object/list/${bucket}`, { method: 'POST', headers: { ...headers, 'content-type': 'application/json' }, body: JSON.stringify({ prefix, limit: 1000, offset, sortBy: { column: 'name', order: 'asc' } }) });
    if (!r.ok) throw new Error(`list ${bucket}/${prefix}: ${r.status} ${await r.text()}`);
    const page = await r.json();
    for (const e of page) {
      const p = prefix ? `${prefix}/${e.name}` : e.name;
      if (e.id) items.push({ path: p, size: e.metadata?.size ?? null });
      else items.push(...await listAll(bucket, p));
    }
    if (page.length < 1000) break; offset += 1000;
  }
  return items;
}

const map = {};
let n = 0, skipped = 0, bytes = 0;
for (const bucket of buckets) {
  const items = await listAll(bucket);
  console.log(`${bucket}: ${items.length} objects`);
  for (const it of items) {
    const dest = join(out, bucket, it.path);
    const publicUrl = `${base}/storage/v1/object/public/${bucket}/${it.path}`;
    map[publicUrl] = `/${bucket}/${it.path}`;
    if (existsSync(dest) && !force) { skipped++; continue; }
    mkdirSync(dirname(dest), { recursive: true });
    // authenticated endpoint works for both public and private buckets when a key is given
    const url = key ? `${base}/storage/v1/object/authenticated/${bucket}/${it.path}` : publicUrl;
    const r = await fetch(url, { headers });
    if (!r.ok) { console.error(`  FAIL ${bucket}/${it.path}: ${r.status}`); process.exitCode = 1; continue; }
    await pipeline(Readable.fromWeb(r.body), createWriteStream(dest));
    n++; bytes += it.size || 0;
  }
}
writeFileSync(mapPath, JSON.stringify(map, null, 2));
console.log(`copied ${n} files (${(bytes / 1048576).toFixed(1)} MB), skipped ${skipped} existing → ${out}; url map → ${mapPath} (${Object.keys(map).length} entries)`);
