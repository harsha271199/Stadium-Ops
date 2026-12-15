"""fix-192: a supervisor scheduled at BOTH venues on a two-venue day sees both.

fix-188 scoped a Concessions Supervisor to the venue of their schedule row. It used only the
first row it found, so a supervisor with a DFA row and a Mountain America Stadium row (Steven,
12/14 Graduation) saw just one venue. Now every one of their rows today counts: the venues they
are scheduled at are theirs, everything else is still hidden. One-venue supervisors, managers,
leads and one-venue days are unchanged."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

rep("""      const me = rows.find(r => tail && String(r.employee_id || '').endsWith(tail));
      const myKey = me ? svVenueKey(me.site) : (u.site ? svVenueKey(u.site) : null);""",
    """      // fix-192: all of this supervisor's rows today — scheduled at both venues = sees both.
      const meRows = rows.filter(r => tail && String(r.employee_id || '').endsWith(tail));
      const me = meRows[0];
      const myKeys = new Set(meRows.length ? meRows.map(r => svVenueKey(r.site)) : (u.site ? [svVenueKey(u.site)] : []));
      const myKey = me ? svVenueKey(me.site) : (u.site ? svVenueKey(u.site) : null);""")
rep("""      if (myKey && venues.size > 1) {
        const mine = venues.get(myKey) || new Set(); other = new Set();
        venues.forEach((s, k) => { if (k !== myKey) s.forEach(x => { if (!mine.has(x)) other.add(x); }); });""",
    """      if (myKeys.size && venues.size > 1) {
        const mine = new Set(); myKeys.forEach(k => (venues.get(k) || new Set()).forEach(x => mine.add(x)));
        other = new Set();
        venues.forEach((s, k) => { if (!myKeys.has(k)) s.forEach(x => { if (!mine.has(x)) other.add(x); }); });""")

t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-14-fix-192'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
