"""fix-194: time sheet shows each shift as its own line.

The time sheet kept one line per person. Someone who checked out and later checked in again
(morning DFA shift + afternoon MAS shift on 12/14, or the 12/04 game-1 close-out and game-2
re-check-in) showed one line from the first Time-In to the last Time-Out, and the hours counted
the gap between the shifts as worked. Now a check-in after a check-out starts a new line with
its own Time-In / Time-Out / breaks / hours, under the stand of that shift, marked
"Shift 1 of 2" / "Shift 2 of 2". Moves during one shift (no check-out) stay one line, as before.
Absent corrections still remove the shift they apply to. Screen, CSV and print all follow."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

rep("""      const map = {};
      att.forEach(r => {
        const k = String(r.employee_id);
        const e = (map[k] = map[k] || { stand:r.stand, stands:[], empId:r.employee_id, name:r.worker_name, timeIn:null, timeOut:null, breaks:[], _openBreak:null, breakMins:0, lastSeen:null, lastStatus:null });""",
"""      // fix-194: checked out, then checked in again later (second shift / second
      // game) = a new line of its own, so the gap between shifts isn't paid.
      const map = {}, tsSegs = [];
      att.forEach(r => {
        const k = String(r.employee_id);
        if (map[k] && map[k].timeIn && map[k].timeOut && r.status === 'working') map[k] = null;
        if (!map[k]) { map[k] = { stand:r.stand, stands:[], empId:r.employee_id, name:r.worker_name, timeIn:null, timeOut:null, breaks:[], _openBreak:null, breakMins:0, lastSeen:null, lastStatus:null }; tsSegs.push(map[k]); }
        const e = map[k];""")
rep("""      const rows = Object.values(map)
        .filter(e => e.lastStatus !== 'absent')""",
"""      const tsKept = tsSegs.filter(e => e.lastStatus !== 'absent' && !(e.timeIn == null && e.lastStatus === 'ended'));
      const tsN = {}, tsI = {};
      tsKept.forEach(e => { const k = String(e.empId); tsN[k] = (tsN[k] || 0) + 1; });
      const rows = tsKept""")
rep("""          note: e.stands.length > 1 ? 'Moved: ' + e.stands.join(' → ') : ''""",
"""          note: [tsN[String(e.empId)] > 1 ? 'Shift ' + (tsI[String(e.empId)] = (tsI[String(e.empId)] || 0) + 1) + ' of ' + tsN[String(e.empId)] : '', e.stands.length > 1 ? 'Moved: ' + e.stands.join(' → ') : ''].filter(Boolean).join(' · ')""")

t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-14-fix-194'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
