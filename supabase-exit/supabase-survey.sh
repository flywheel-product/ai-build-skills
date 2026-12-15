#!/usr/bin/env bash
# supabase-survey.sh — inventory everything an app depends on in a Supabase project
#
# Answers, in one run, the questions the exit plan needs: which tables and how
# many rows, which functions/triggers/policies/extensions exist, what is in
# storage, how many auth users, and every Supabase client call pattern in the
# repo (from/rpc/storage/auth/channel). Run it BEFORE writing the plan and
# again right before cutover (the numbers become the parity baseline).
#
# Usage:  supabase-survey.sh <project-ref> [repo-dir]
#   Needs a Supabase personal access token in SUPABASE_ACCESS_TOKEN, or (macOS)
#   stored in the keychain under the service name 'Supabase CLI'.
set -euo pipefail
REF="${1:?project ref (the subdomain of https://<ref>.supabase.co)}"
REPO="${2:-.}"
TOKEN="${SUPABASE_ACCESS_TOKEN:-$(security find-generic-password -s 'Supabase CLI' -w 2>/dev/null || true)}"
[ -n "$TOKEN" ] || { echo "no SUPABASE_ACCESS_TOKEN and no keychain entry 'Supabase CLI'" >&2; exit 1; }

q() { # run SQL through the Management API and print the JSON result
  node -e 'process.stdout.write(JSON.stringify({query: process.argv[1]}))' "$1" > /tmp/supabase-survey-q.json
  curl -s -X POST "https://api.supabase.com/v1/projects/$REF/database/query" \
    -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
    --data-binary @/tmp/supabase-survey-q.json
  echo
}

echo "## Database"
q "select pg_size_pretty(pg_database_size(current_database())) as db_size,
   (select count(*) from pg_tables where schemaname='public') as tables,
   (select count(*) from pg_views where schemaname='public') as views,
   (select count(*) from pg_proc p join pg_namespace n on n.oid=p.pronamespace where n.nspname='public') as functions,
   (select count(*) from pg_trigger t join pg_class c on c.oid=t.tgrelid join pg_namespace n on n.oid=c.relnamespace where n.nspname='public' and not t.tgisinternal) as triggers,
   (select count(*) from pg_policies where schemaname='public') as policies,
   (select count(*) from auth.users) as auth_users"
echo "## Rows per table (pg_stat estimate — run ANALYZE first for exact)"
q "select relname as t, n_live_tup as n from pg_stat_user_tables where schemaname='public' order by relname"
echo "## Functions (RPCs + trigger functions) — each one is server logic to port"
q "select p.proname as name, pg_get_function_identity_arguments(p.oid) as args, l.lanname as lang, p.prosecdef as security_definer from pg_proc p join pg_namespace n on n.oid=p.pronamespace join pg_language l on l.oid=p.prolang where n.nspname='public' order by 1"
echo "## Triggers"
q "select t.tgname as trigger, c.relname as tbl, p.proname as fn from pg_trigger t join pg_class c on c.oid=t.tgrelid join pg_namespace n on n.oid=c.relnamespace join pg_proc p on p.oid=t.tgfoid where n.nspname='public' and not t.tgisinternal"
echo "## Policies per table (anything not 'authenticated'-scoped is a red flag)"
q "select tablename, count(*) as policies, string_agg(distinct array_to_string(roles, ','), ' | ') as roles from pg_policies where schemaname='public' group by tablename order by 1"
echo "## Extensions"
q "select extname from pg_extension where extname not in ('plpgsql') order by 1"
echo "## Foreign keys into auth.users (must be remapped — auth users are not migrated)"
q "select conrelid::regclass as tbl, conname from pg_constraint c join pg_class r on r.oid=c.conrelid join pg_namespace n on n.oid=r.relnamespace where c.confrelid = 'auth.users'::regclass and n.nspname='public'"
echo "## Storage"
q "select b.name as bucket, b.public, count(o.id) as objects, round(coalesce(sum((o.metadata->>'size')::bigint),0)/1048576.0,1) as mb from storage.buckets b left join storage.objects o on o.bucket_id=b.id group by b.name, b.public order by 1"
echo "## Columns that store storage URLs (need rewriting after the file move)"
q "select table_name, column_name from information_schema.columns where table_schema='public' and (column_name ilike '%url%' or column_name ilike '%image%' or column_name ilike '%photo%' or column_name ilike '%logo%') order by 1,2"
echo "## Auth users (emails only)"
q "select email, created_at::date, last_sign_in_at::date from auth.users order by created_at"
echo "## Edge functions"
curl -s "https://api.supabase.com/v1/projects/$REF/functions" -H "Authorization: Bearer $TOKEN"; echo

echo
echo "## Client call patterns in $REPO/src"
if [ -d "$REPO/src" ]; then
  grep -rho "supabase\.\(from\|rpc\|storage\|auth\|channel\|functions\)\b" "$REPO/src" | sort | uniq -c || true
  echo "### rpc calls"; grep -rn "\.rpc(" "$REPO/src" | sed 's/^\(.\{0,140\}\).*/\1/' || echo "(none)"
  echo "### storage calls"; grep -rn "storage\.from(" "$REPO/src" | sed 's/^\(.\{0,140\}\).*/\1/' || echo "(none)"
  echo "### auth calls"; grep -rn "supabase\.auth\." "$REPO/src" | sed 's/^\(.\{0,140\}\).*/\1/' || echo "(none)"
  echo "### realtime"; grep -rn "\.channel(" "$REPO/src" | sed 's/^\(.\{0,140\}\).*/\1/' || echo "(none)"
  echo "### repo/data layer size"; wc -l "$REPO"/src/lib/*repo*/*.ts 2>/dev/null | tail -1 || echo "(no repo dir found — grep for createClient users)"
  echo "### VITE_/NEXT_PUBLIC_ supabase env"; grep -rho "\(VITE\|NEXT_PUBLIC\)_SUPABASE_[A-Z_]*" "$REPO/src" "$REPO"/*.ts "$REPO"/Dockerfile 2>/dev/null | sort -u || true
fi
echo
echo "## Other repos on this machine pointing at the same project (must migrate together or keep Supabase for them)"
# .env files AND the Supabase CLI's link files — a repo with no local .env can still be linked to the project.
for d in "$REPO"/../*/; do
  for f in "$d".env "$d".env.local "$d".env.production "$d"supabase/.temp/linked-project.json "$d"supabase/config.toml "$d"CLAUDE.md; do
    [ -f "$f" ] && grep -q "$REF" "$f" 2>/dev/null && echo "  $d  ($(basename "$f"))"
  done
done | sort -u; echo "  (end — also check each app's hosting env vars; a laptop clone may lack them)"
