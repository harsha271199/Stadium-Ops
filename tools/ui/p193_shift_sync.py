"""fix-193: two shifts on one day stay on the right stand.

The 30-second "were you moved?" check (syncMyStandFromSchedule) read today's schedule without
start/end times, so for someone with a morning DFA shift and an afternoon MAS shift it could not
tell which shift was on and took the first row the database returned — the afternoon stand.
12/14: Avinash (113P morning) was moved to 210 at 9:01 AM, Vidya (BEV MKT) did 232's Count In
at 7:32 AM. It now reads the times and picks the shift happening now (same rule as sign-in)."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
rep("&is_test=neq.true&select=employee_id,worker_name,location,event_name,role').catch(()=>({_err:true}));\n  if(rows._err||!Array.isArray(rows)||!rows.length)return;\n  const mine=",
    "&is_test=neq.true&select=employee_id,worker_name,location,event_name,role,start_time,end_time').catch(()=>({_err:true}));\n  if(rows._err||!Array.isArray(rows)||!rows.length)return;\n  const mine=")
t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-14-fix-193'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
