"""fix-185: "premium polish" — closes the gap between the mockups and the app.
1. Public Sans everywhere (font files shipped in /fonts, phone font as fallback while they load).
2. Live status chips on the home tiles (leads, supervisors, workers who see tiles, managers):
   Checks "Next: Count In" / "3 of 5 done" / "All done", Requests "1 on the way" / "2 waiting" /
   "Nothing open", Food Safety "Not logged yet" / "Sanitizer 2 of 3" / "Logged", My Team
   "4 of 6 here". Read-only, same reads the screens already use; refresh every minute on home.
3. Leftover emoji removed from chat recipients / who-answers, team times and the manager
   inventory list; all-caps role pills read "Manager", "Support manager"…; old inner lists restyled.
4. Text sizes brought to the mockup scale (titles 18–20, card titles 15–16, details 13)."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

FACES = ''.join("@font-face{font-family:'Public Sans';font-style:normal;font-weight:%d;font-display:swap;src:url('fonts/public-sans-latin-%d-normal.woff2') format('woff2')}" % (w, w) for w in (400, 500, 600, 700, 800))
CSS = '\n  /* fix-185: premium polish */\n  ' + FACES + r'''
  body,button,input,select,textarea{font-family:'Public Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',sans-serif}
  .lt-chip{display:inline-flex;align-items:center;align-self:flex-start;gap:5px;margin-top:auto;font-size:12px;font-weight:800;line-height:1;padding:6px 10px;border-radius:999px;background:var(--bg-elevated);color:var(--text-2);white-space:nowrap}
  .lt-chip.ok{background:#E7F6EC;color:#15803D}.lt-chip.warn{background:#FDF1E3;color:#8A4205}.lt-chip.bad{background:#FDECEE;color:#9B0C24}.lt-chip.info{background:#E6EDFB;color:#163E91}
  [data-theme="dark"] .lt-chip.ok{background:rgba(22,163,74,.2);color:#6EE7A0}[data-theme="dark"] .lt-chip.warn{background:rgba(217,119,6,.2);color:#F7C58A}[data-theme="dark"] .lt-chip.bad{background:rgba(200,16,46,.2);color:#FF8A9A}[data-theme="dark"] .lt-chip.info{background:rgba(59,130,246,.18);color:#9DB8FF}
  .action-tile:has(.lt-chip) .tile-badge{display:none!important}
  .role-badge{text-transform:lowercase!important;letter-spacing:0!important}
  .role-badge::first-letter{text-transform:uppercase}
  #mgr-inv-list .section-title{text-transform:none;letter-spacing:0;font-size:13px;font-weight:800;color:var(--text-2)}
  #mgr-inv-list .card{border:1px solid var(--border)!important;border-left:1px solid var(--border)!important;border-radius:14px;box-shadow:none;padding:14px!important}
  #mgr-inv-list .card > div:first-child > div:first-child > div:first-child{font-size:15px!important;font-weight:800!important}
  #mgr-inv-list .card > div:first-child > div:first-child > div:nth-child(2){font-size:13px!important}
  /* mockup type scale */
  :is(#screen-submenu-checks,#screen-submenu-requests,#screen-food-safety,#screen-my-team,#screen-inventory) .page-title{font-size:20px!important}
  #screen-bedcheck .mgr-v10-tool-back b{font-size:20px}
  :is(#screen-home,#mgr-simple-shell) .stand-card .full-name{font-size:18px!important}
  :is(#screen-home,#mgr-simple-shell) .action-tile .tile-label{font-size:16px!important}
  :is(#screen-home,#mgr-simple-shell) .action-tile .tile-sub{font-size:13px!important}
  :is(#screen-home,#mgr-simple-shell) .big-action .text>div:first-child{font-size:15px!important}
  #screen-home #worker-actions .big-action .text>div:first-child{font-size:16px!important}
  #screen-submenu-checks .chk-tl{font-size:16px}#screen-submenu-checks .chk-ts{font-size:13px}
  #screen-submenu-requests .rq-o-t{font-size:18px}#screen-submenu-requests .rq-what{font-size:15px}
  #screen-submenu-requests .sub-menu-btn:not(.rq-order) .smb-label{font-size:15px}
  #screen-inventory .inv-row-name{font-size:15px}
  #screen-my-team .mt-name{font-size:16px}
  #screen-food-safety .fs-unit-name{font-size:15px}
  #lh-top .lh-brand,#mg-top .mg-brand{font-size:17px}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

JS = r'''
// ── fix-185: live status chips on home tiles (read-only) + emoji clean-up ──
function ltStand() {
  if (typeof isManagerOpsSession === 'function' && isManagerOpsSession()) { const s = document.getElementById('mgr-simple-stand-select'); return (s && s.value) || state.activeStand || ''; }
  try { return getOperationalStand(getRequesterIdentity()) || (state.user && state.user.stand) || ''; } catch (e) { return (state.user && state.user.stand) || ''; }
}
function ltSetChip(tile, txt, cls) {
  if (!tile) return; let c = tile.querySelector('.lt-chip');
  if (!txt) { if (c) c.remove(); return; }
  if (!c) { c = document.createElement('span'); c.className = 'lt-chip'; tile.appendChild(c); }
  c.className = 'lt-chip ' + (cls || ''); c.textContent = txt;
}
function ltTile(on) { return document.querySelector('.screen.active .action-tile[onclick="' + on + '"]'); }
async function ltRefresh() {
  const scr = state.currentScreen; if (scr !== 'screen-home' && scr !== 'screen-bedcheck') return;
  const stand = ltStand();
  if (!stand) { state._ltRetry = (state._ltRetry || 0) + 1; if (state._ltRetry < 12) setTimeout(() => { ltRefresh().catch(() => {}); }, 1500); return; }
  state._ltRetry = 0;
  const seq = (state._ltSeq || 0) + 1; state._ltSeq = seq;
  const mgr = scr === 'screen-bedcheck';
  const T = { checks: ltTile(mgr ? 'mgrSimpleChecks()' : 'goChecks()'), req: ltTile(mgr ? 'mgrSimpleRequests()' : "showScreen('screen-submenu-requests')"),
    food: ltTile(mgr ? 'mgrSimpleFoodSafety()' : 'goFoodSafety()'), team: ltTile(mgr ? 'mgrSimpleTeam()' : 'goMyTeamTileTapped()') };
  if (!T.checks && !T.req && !T.food && !T.team) return;
  const day = stadiumDay();
  const [cs, stockRes, kitchenRows, itRes, fsRows, sched, att] = await Promise.all([
    T.checks ? api('getAllChecksStatus', { stand }).catch(() => null) : null,
    T.req ? api('getMyRequests', { stand }).catch(() => ({ requests: [] })) : null,
    T.req ? kitchenFetchRequests().catch(() => []) : null,
    T.req ? api('getMyITIssues', { stand }).catch(() => ({ issues: [] })) : null,
    T.food ? sb('food_safety_logs?stand=eq.' + encodeURIComponent(stand) + '&log_date=eq.' + day + '&select=sanitizer_data,units_data,cooking_data,holding_data').catch(() => null) : null,
    T.team ? sb('schedule?event_date=eq.' + day + '&location=eq.' + encodeURIComponent(stand) + '&select=employee_id').catch(() => null) : null,
    T.team ? sb('attendance?updated_at=gte.' + stadiumDayStartISO() + '&stand=eq.' + encodeURIComponent(stand) + '&order=updated_at.desc&select=employee_id,status').catch(() => null) : null]);
  if (seq !== state._ltSeq || state.currentScreen !== scr) return;
  if (T.checks && cs && cs.ok) {
    const s = (cs.stands || []).find(x => x.stand === stand) || {};
    const order = [['opening', 'Opening'], ['countIn', 'Count In'], ['during', 'During'], ['countOut', 'Count Out'], ['closing', 'Closing']];
    const done = order.filter(([k]) => s[k]).length, next = order.find(([k]) => !s[k]);
    ltSetChip(T.checks, done === 5 ? 'All 5 done' : done ? done + ' of 5 done · Next: ' + next[1] : 'Next: ' + next[1], done === 5 ? 'ok' : done ? 'warn' : 'bad');
  }
  if (T.req && stockRes) {
    const way = r => r.status === 'On the way' || r.status === 'on_the_way';
    const open = [...(stockRes.requests || []).filter(r => r.status === 'Pending' || r.status === 'On the way'),
      ...(kitchenRows || []).filter(r => r.stand === stand && !['delivered', 'cancelled'].includes(r.status)),
      ...((itRes && itRes.issues) || []).filter(r => r.status === 'Pending' || r.status === 'On the way')];
    const w = open.filter(way).length, wait = open.length - w;
    ltSetChip(T.req, !open.length ? 'Nothing open' : w ? w + ' on the way' + (wait ? ' · ' + wait + ' waiting' : '') : wait + ' waiting', !open.length ? 'ok' : w ? 'info' : 'bad');
  }
  if (T.food && Array.isArray(fsRows)) {
    const r = fsRows[0], san = r && r.sanitizer_data ? ['setup', 'mid', 'close'].filter(k => r.sanitizer_data[k] && String(r.sanitizer_data[k].ppm || '').trim()).length : 0;
    ltSetChip(T.food, !r ? 'Not logged yet' : san === 3 ? 'Sanitizer 3 of 3' : 'Sanitizer ' + san + ' of 3', !r ? 'warn' : san === 3 ? 'ok' : 'warn');
  }
  if (T.team && Array.isArray(sched)) {
    const ids = new Set(sched.map(x => String(x.employee_id)));
    const me = String((state.user && state.user.empId) || (state.staffAccount && state.staffAccount.empId) || ''); ids.delete(me);
    const last = {}; (Array.isArray(att) ? att : []).forEach(a => { if (!(a.employee_id in last)) last[a.employee_id] = a.status; });
    const here = [...ids].filter(id => last[id] === 'working' || last[id] === 'break').length;
    if (ids.size) ltSetChip(T.team, here + ' of ' + ids.size + ' here', here === ids.size ? 'ok' : here ? 'warn' : 'bad'); else ltSetChip(T.team, '');
  }
}
setInterval(() => { if (!document.hidden) ltRefresh().catch(() => {}); }, 60000);
const LT_EMOJI = /(?:[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}\u{2190}-\u{21FF}\u{2300}-\u{23FF}]️?‍?)+\s?/gu;
function ltStripEmoji(root) {
  if (!root) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n;
  while ((n = w.nextNode())) { const v = n.nodeValue; if (LT_EMOJI.test(v)) { LT_EMOJI.lastIndex = 0; const nv = v.replace(LT_EMOJI, ''); if (nv !== v) n.nodeValue = nv; } LT_EMOJI.lastIndex = 0; }
}
(function () { const go = () => ['chat-to', 'chat-who', 'chat-to-note', 'mgr-inv-list', 'my-team-list'].forEach(id => { const el = document.getElementById(id); if (!el) return; let busy = false;
    new MutationObserver(() => { if (busy) return; busy = true; try { ltStripEmoji(el); } finally { busy = false; } }).observe(el, { childList: true, subtree: true, characterData: true }); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
'''
rep("function renderGameDayInfo(){", JS + "\nfunction renderGameDayInfo(){")
# refresh chips when the home screens open and when a manager changes working stand
rep("  if (id === 'screen-submenu-requests') {", "  if (id === 'screen-home' || id === 'screen-bedcheck') { state._ltRetry = 0; setTimeout(() => { ltRefresh().catch(() => {}); }, 900); }\n  if (id === 'screen-submenu-requests') {")
m = re.search(r"function mgrSimpleStandChanged\(\)\{", t)
if not m: raise SystemExit('mgrSimpleStandChanged')
t = t[:m.end()] + "setTimeout(()=>{ltRefresh().catch(()=>{});},600);" + t[m.end():]
t2 = re.sub(r"BUILD_TAG = '2026-11-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-11-30-fix-185'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
