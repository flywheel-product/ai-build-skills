#!/usr/bin/env bash
# parity-check.sh — prove the target Postgres holds exactly the source's data
#
# For every table in the public schema: row count and an order-independent md5
# of every row (as text), on BOTH databases, then a diff. Run it after the
# import and again at the end of the freeze window right before the flip.
# Any table that differs is a stop-the-cutover signal.
#
# Usage:  SRC_URL=postgresql://... DST_URL=postgresql://... parity-check.sh [table ...]
#   SRC_URL: the Supabase pooler URL (session mode, port 5432, user postgres.<ref>)
#   DST_URL: the Railway Postgres DATABASE_URL
# Needs psql. Exits 1 on any mismatch.
set -euo pipefail
: "${SRC_URL:?}" "${DST_URL:?}"
if [ $# -gt 0 ]; then TABLES="$*"; else
  TABLES=$(psql "$SRC_URL" -At -c "select tablename from pg_tables where schemaname='public' order by 1")
fi
fp() { # fingerprint one table on one db: "<count> <md5>"
  local url=$1 t=$2
  psql "$url" -At -c "select count(*)::text || ' ' || coalesce(md5(string_agg(md5(row_to_json(r)::text), '' order by md5(row_to_json(r)::text))), 'empty') from public.\"$t\" r" 2>&1 | tail -1
}
fail=0
printf "%-32s %-40s %-40s\n" TABLE SOURCE TARGET
for t in $TABLES; do
  s=$(fp "$SRC_URL" "$t"); d=$(fp "$DST_URL" "$t")
  if [ "$s" = "$d" ]; then mark="ok"; else mark="MISMATCH"; fail=1; fi
  printf "%-32s %-40s %-40s %s\n" "$t" "$s" "$d" "$mark"
done
[ $fail -eq 0 ] && echo "parity: OK" || { echo "parity: MISMATCH — do not cut over"; exit 1; }
