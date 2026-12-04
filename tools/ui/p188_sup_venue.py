"""fix-188: supervisors only see their own venue when two venues run on the same day.
When today's schedule has stands at more than one venue (e.g. football at Mountain America
Stadium and volleyball at DFA), a signed-in Concessions Supervisor only gets rows for stands
at the venue they are scheduled at: people, checks, counts, food safety, requests, transfers,
chat. Rows that belong to the OTHER venue's stands are dropped when they are read; nothing is
written or deleted. Their own venue works exactly as before. Managers, admins, leads (incl.
multi-stand leads) and warehouse are unchanged. One venue today = no change at all."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

JS = r'''// fix-188: venue scope for supervisors on two-venue days (see svScope below).
const SV_SEL = 'select=location,site,event_date,employee_id';
function svVenueKey(site) { const s = String(site || '').trim(); return /dfa|desert\s*financial/i.test(s) ? 'DFA' : (s.toLowerCase() || '?'); }
function svIsScopedUser() {
  const u = (typeof state !== 'undefined') && state.user;
  return !!(u && u.role === 'supervisor' && !(Array.isArray(u.supervisorStands) && u.supervisorStands.length) && !state.staffAccount);
}
function svNeedRefresh(path) {
  if (!svIsScopedUser() || String(path).indexOf(SV_SEL) >= 0) return false;
  const key = state.user.empId + '|' + stadiumDay();
  return state._svKey !== key || Date.now() - (state._svAt || 0) > 300000;
}
async function svVenueRefresh() {
  if (state._svP) return state._svP;
  state._svP = (async () => {
    try {
      const u = state.user, key = u.empId + '|' + stadiumDay();
      const days = [...new Set([stadiumDay(), localISODate()])].join(',');
      const rows = await sb('schedule?is_test=not.is.true&event_date=in.(' + days + ')&' + SV_SEL);
      if (!Array.isArray(rows)) return;
      const tail = String(u.empId || '').slice(-5);
      const me = rows.find(r => tail && String(r.employee_id || '').endsWith(tail));
      const myKey = me ? svVenueKey(me.site) : (u.site ? svVenueKey(u.site) : null);
      const venues = new Map();
      rows.forEach(r => { if (!r.location) return; const k = svVenueKey(r.site); if (!venues.has(k)) venues.set(k, new Set()); venues.get(k).add(r.location); });
      let other = null;
      if (myKey && venues.size > 1) {
        const mine = venues.get(myKey) || new Set(); other = new Set();
        venues.forEach((s, k) => { if (k !== myKey) s.forEach(x => { if (!mine.has(x)) other.add(x); }); });
        if (!other.size) other = null;
      }
      state._svOther = other; state._svKey = key; state._svAt = Date.now();
      state._svVenue = other ? (myKey === 'DFA' ? 'DFA' : (me && me.site) || u.site || '') : '';
      const sub = document.querySelector('#screen-all-live .page-sub');
      if (sub) sub.textContent = state._svVenue ? state._svVenue + ' stands · live' : 'All stands · live';
    } catch (e) {} finally { state._svP = null; }
  })();
  return state._svP;
}
// Drop rows whose stand(s) all belong to the other venue today. Reads only; config tables untouched.
function svScope(path, isWrite, v) {
  try {
    if (isWrite || !Array.isArray(v) || !v.length || !svIsScopedUser()) return v;
    const o = state._svOther; if (!o || !o.size) return v;
    const p = String(path);
    if (p.indexOf(SV_SEL) >= 0 || /^(staff_|cart_|app_|stands\b|stand_sheets|npo_|premium|zone_|game_day|rpc\/)/.test(p)) return v;
    const K = ['stand', 'location', 'from_stand', 'to_stand'];
    return v.filter(r => {
      if (!r || typeof r !== 'object') return true;
      let seen = 0, oth = 0;
      for (const k of K) { const x = r[k]; if (x) { seen++; if (o.has(String(x))) oth++; } }
      return !seen || oth < seen;
    });
  } catch (e) { return v; }
}
'''
rep("async function sb(path, opts = {}, tries = 2) {", JS + "async function sb(path, opts = {}, tries = 2) {")
rep("  const isWrite = opts.method && ['POST','PATCH','PUT','DELETE'].includes(opts.method);\n",
    "  const isWrite = opts.method && ['POST','PATCH','PUT','DELETE'].includes(opts.method);\n"
    "  if (!isWrite && svNeedRefresh(path)) { try { await svVenueRefresh(); } catch (e) {} }\n")
rep("try { return JSON.parse(text); } catch(e) { return {}; }",
    "let _j; try { _j = JSON.parse(text); } catch(e) { return {}; } return svScope(path, isWrite, _j);")

# Stand Status also adds NPO-run stands outside the schedule; apply the same venue rule there.
rep("      // A directly selected stand must get its own status object even when\n",
    "      if (!data.stand && svIsScopedUser() && state._svOther && state._svOther.size) stands = stands.filter(x => !state._svOther.has(x));\n      // A directly selected stand must get its own status object even when\n")
t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-04-fix-188'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
