"""fix-187: warehouse look + easy golf cart access.
- Carts (warehouse manager): "Who can drive" = the whole warehouse team in one list with
  Give access / Remove, plus a search box that finds anyone (any staff login or anyone on a
  schedule). Remove only turns access off (is_active=false) — nothing is deleted. The old
  ID form stays as a small "Add by employee ID" fallback. Same cart_drivers table, same
  key check at checkout (driver id ends with the person's id).
- Inner-screen headers (Checks, Requests, Count, Food Safety, My Team, Chat, All Stands Live,
  Stand Status, tracker...) get the iPhone status-bar space back, so the back button is tappable.
- Warehouse employee header = mockup header (red kicker + bold title, SVG icon buttons),
  sentence-case role label, no emoji on job cards / buttons, "Assigned to you" / "Urgent"
  pills, quieter card borders, each Short/Can't-fill row says which order it is for when a
  stand has more than one."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=20: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

CSS = r'''
  /* fix-187: warehouse employee header + cards */
  #screen-warehouse:not(.wx-on) .brand-header{background:var(--bg-card);border-bottom:1px solid var(--border);padding:calc(env(safe-area-inset-top) + 14px) 16px 12px;align-items:center}
  #screen-warehouse:not(.wx-on) .brand-logo,#screen-warehouse #wh-name,#screen-warehouse #push-btn-wh{display:none!important}
  #screen-warehouse #wh-role-label{font-size:13px!important;font-weight:700;letter-spacing:0!important;text-transform:none;margin:0 0 2px}
  #wh-hdr-title{font-size:20px;font-weight:800;line-height:1.15;color:var(--text)}
  #screen-warehouse .header-actions{gap:8px}
  #screen-warehouse .header-actions .wh-ib{width:44px!important;height:44px!important;min-width:44px;border-radius:12px!important;border:1px solid var(--border-strong)!important;background:var(--bg-card)!important;color:var(--text)!important;display:flex;align-items:center;justify-content:center;padding:0!important;font-size:0!important;box-shadow:none}
  #screen-warehouse .header-actions .wh-ib::after{content:none;display:none}
  #screen-warehouse .wh-hello .hi{font-size:22px;font-weight:800}
  #screen-warehouse .delivery-card > span:first-child{display:none}
  #screen-warehouse .delivery-card{border:1px solid var(--border)!important;background:var(--bg-card)!important}
  #screen-warehouse .delivery-card.mine{border-color:#9DB2E3!important}
  #screen-warehouse .delivery-card.urgent{border:2px solid #C8102E!important}
  #screen-warehouse .delivery-urgent-badge{display:inline-block;background:#FBE7EA!important;color:#9B0E24!important;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:800;margin-bottom:4px}
  .wh-tag{display:inline-block;font-size:12px;font-weight:800;color:#163E91;background:#E8EEFB;border-radius:999px;padding:2px 9px;margin-left:6px;vertical-align:2px}
  [data-theme="dark"] .wh-tag{background:rgba(157,184,255,.16);color:#9DB8FF}
  [data-theme="dark"] #screen-warehouse .delivery-urgent-badge{background:rgba(255,138,154,.16)!important;color:#FF8A9A!important}
  #screen-warehouse .delivery-card .delivery-status{font-weight:700;color:var(--text-2)}
  .wh-fix-what{font-size:12px;font-weight:700;color:var(--text-2);margin:10px 0 -2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  #screen-warehouse .wh-fix-btn{background:var(--bg-card)!important;border:1px solid var(--border-strong)!important;color:var(--text)!important;box-shadow:none}
  #screen-warehouse .wh-fix-btn.no{color:#C8102E!important;border-color:#F2B8C1!important}
  #screen-warehouse .wh-emp-actions button{background:var(--bg-card);border:1px solid var(--border-strong);color:var(--text);box-shadow:none;display:flex;align-items:center;justify-content:center;gap:8px}
  /* fix-187: inner-screen headers leave room for the iPhone clock/notch again (installed app runs
     full-screen; fix-178..186 headers had dropped it, so the back button sat under the status bar) */
  .screen .page-header{padding-top:calc(env(safe-area-inset-top) + 14px)!important}
  #screen-inventory .page-header{padding-top:calc(env(safe-area-inset-top) + 12px)!important}
  /* fix-187: Carts pane */
  #wh-mode-cart .card{border-radius:16px;box-shadow:none;border:1px solid var(--border)}
  #wh-mode-cart .wxd-key{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:52px;border-radius:14px;border:0;background:#16181D;color:#fff;font-size:16px;font-weight:800;font-family:inherit;margin-bottom:14px;cursor:pointer}
  [data-theme="dark"] #wh-mode-cart .wxd-key{background:#fff;color:#16181D}
  .wxd-h{display:flex;justify-content:space-between;align-items:baseline;gap:8px}
  .wxd-h b{font-size:17px;font-weight:800}
  .wxd-h span{font-size:13px;font-weight:700;color:var(--text-2)}
  .wxd-sub{font-size:13px;color:var(--text-2);margin:2px 0 10px;line-height:1.4}
  #wxd-q{border-radius:12px;min-height:48px;margin:0 0 4px}
  .wxd-sec{font-size:13px;font-weight:800;color:var(--text-2);margin:16px 0 2px}
  .wxd-row{display:flex;align-items:center;gap:10px;padding:10px 0;border-top:1px solid var(--border)}
  .wxd-sec + .wxd-row{border-top:0}
  .wxd-row > div{flex:1;min-width:0}
  .wxd-row b{display:block;font-size:15px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .wxd-row small{display:block;font-size:12px;color:var(--text-2)}
  .wxd-btn{min-height:40px;border-radius:999px;padding:0 16px;font-size:14px;font-weight:800;white-space:nowrap;font-family:inherit;cursor:pointer;flex-shrink:0}
  .wxd-btn.give{background:#16181D;color:#fff;border:1px solid #16181D}
  [data-theme="dark"] .wxd-btn.give{background:#fff;color:#16181D;border-color:#fff}
  .wxd-btn.rm{background:var(--bg-card);color:#C8102E;border:1px solid #F2B8C1}
  .wxd-btn:disabled{opacity:.5}
  .wxd-ok{display:inline-block;font-size:11px;font-weight:800;color:#166534;background:#E6F4EA;border-radius:999px;padding:1px 8px;margin-left:6px;vertical-align:1px}
  [data-theme="dark"] .wxd-ok{background:rgba(74,222,128,.15);color:#86EFAC}
  .wxd-empty{font-size:13px;color:var(--text-2);padding:10px 0}
  .wxd-more{margin-top:14px;border-top:1px solid var(--border);padding-top:10px}
  .wxd-more summary{font-size:14px;font-weight:800;color:var(--text-2);cursor:pointer;min-height:36px;display:flex;align-items:center}
  .wxd-more .form-input{border-radius:12px;min-height:48px}
  .wxd-more .btn{border-radius:14px;min-height:48px;font-weight:800;box-shadow:none}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# ---- header (warehouse screen only) ----
a = t.index('<div class="screen" id="screen-warehouse">'); b = t.index('<div class="header-actions">', a); c = t.index('</div>', t.index('staffLogout()', b))
blk = t[a:c]
for old, new in [
    ('<div class="brand-venue" id="wh-name">Auto-refresh 10s</div>',
     '<div id="wh-hdr-title">My jobs</div><div class="brand-venue" id="wh-name">Auto-refresh 10s</div>'),
    ('<button class="theme-toggle" onclick="toggleTheme()" aria-label="Toggle light/dark theme">🌗</button>',
     '<button class="theme-toggle wh-ib" onclick="toggleTheme()" aria-label="Toggle light/dark theme">' + SV('<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>') + '</button>'),
    ('<button class="back-btn" aria-label="Log out" title="Log out" onclick="staffLogout()">×</button>',
     '<button class="back-btn wh-ib" aria-label="Sign out" title="Sign out" onclick="staffLogout()">' + SV('<path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3"/><path d="M10 17l-5-5 5-5M5 12h11"/>') + '</button>')]:
    if blk.count(old) != 1: raise SystemExit('wh header anchor ' + old[:60])
    blk = blk.replace(old, new)
t = t[:a] + blk + t[c:]

rep("const roleLabel = isWhMgr ? 'WAREHOUSE MANAGER' : isWhSup ? 'WAREHOUSE SUPERVISOR' : 'WAREHOUSE EMPLOYEE';",
    "const roleLabel = isWhMgr ? 'Warehouse manager' : isWhSup ? 'Warehouse supervisor' : 'Warehouse';")
rep("  if (headerLabel) headerLabel.textContent = roleLabel;\n",
    "  if (headerLabel) headerLabel.textContent = roleLabel;\n  { const ht = document.getElementById('wh-hdr-title'); if (ht) ht.textContent = isWhEmp ? 'My jobs' : 'Warehouse'; }\n")
rep("strip.innerHTML = '<div class=\"hi\">Hi ' + escapeHtml(first || 'there') + ' 👋</div>",
    "strip.innerHTML = '<div class=\"hi\">Hi ' + escapeHtml(first || 'there') + '</div>")

# ---- job cards ----
rep("""const urgentBadge = (s.urgent && !mine) ? '<div class="delivery-urgent-badge">🔴 URGENT</div>' : '';""",
    """const urgentBadge = (s.urgent && !mine) ? '<div class="delivery-urgent-badge">Urgent</div>' : '';""")
rep("""const tag=s.transferMine?'<span style="display:inline-block;font-size:10px;font-weight:800;color:#fff;background:var(--asu-maroon);border-radius:6px;padding:1px 6px;margin-left:6px;vertical-align:1px">ASSIGNED TO YOU</span>':'';""",
    """const tag=s.transferMine?'<span class="wh-tag">Assigned to you</span>':'';""")
rep("==myName).map(whFixActionsHtml).join(''):''}</div>",
    "==myName).map((r,i,a)=>whFixActionsHtml(r,a.length>1)).join(''):''}</div>")
rep("""function whFixActionsHtml(r) {
  if (!canFixStockRequest() || !r || !['Pending', 'On the way'].includes(r.status)) return '';
  const id = escapeAttr(String(r.id));
  return '<div class="wh-fix-row">""",
    """function whFixActionsHtml(r, showWhat) {
  if (!canFixStockRequest() || !r || !['Pending', 'On the way'].includes(r.status)) return '';
  const id = escapeAttr(String(r.id));
  return (showWhat === true && r.items ? '<div class="wh-fix-what">' + escapeHtml(String(r.items)) + '</div>' : '') + '<div class="wh-fix-row">""")

# ---- Carts pane: who can drive ----
rep("""        '<button class="btn btn-ghost" onclick="goGolfCart()" style="width:100%;margin-bottom:14px"><svg width="15" height="14" style="vertical-align:-2px"><use href="#gc-icon"/></svg> Take / return a key yourself</button>' +""",
    """        '<button class="wxd-key" onclick="goGolfCart()"><svg width="18" height="16"><use href="#gc-icon"/></svg> Take / return a key yourself</button>' +""")
rep("""        '<div class="card" style="padding:14px;margin-bottom:14px">' +
          '<div style="font-weight:700;font-size:14px;margin-bottom:8px">➕ Approve a driver</div>' +
          '<input class="form-input" type="text" id="wh-adm-drv-id" placeholder="Employee ID (last 5 digits)" maxlength="5">' +
          '<input class="form-input" type="text" id="wh-adm-drv-name" placeholder="Full name">' +
          '<button class="btn btn-primary" onclick="adminAddDriver()" style="margin-top:6px">Add driver →</button>' +
        '</div>' +
        '<div style="font-size:11.5px;color:var(--text-3);margin:2px 0 8px">Only people on this list can take cart keys.</div>' +
        '<div id="wh-adm-drv-list" style="margin-top:10px"><div class="loading"><div class="spinner"></div>Loading...</div></div>' +""",
    """        '<div class="card" style="padding:14px;margin-bottom:14px">' +
          '<div class="wxd-h"><b>Who can drive</b><span id="wxd-count"></span></div>' +
          '<div class="wxd-sub">Tap <b>Give access</b> and they can take a key right away. <b>Remove</b> only turns it off — nothing is deleted.</div>' +
          '<input class="form-input" type="search" id="wxd-q" placeholder="Search anyone by name or ID" oninput="wxdSearch()" autocomplete="off">' +
          '<div id="wxd-list"><div class="loading"><div class="spinner"></div>Loading...</div></div>' +
          '<details class="wxd-more"><summary>Not found? Add by employee ID</summary>' +
            '<input class="form-input" type="text" id="wh-adm-drv-id" placeholder="Full employee ID" inputmode="numeric">' +
            '<input class="form-input" type="text" id="wh-adm-drv-name" placeholder="Name (Last, First)">' +
            '<button class="btn btn-ghost" onclick="wxdAddById()" style="margin-top:6px">Give access</button>' +
          '</details>' +
          '<div id="wh-adm-drv-list" style="display:none"></div>' +
        '</div>' +""")
rep("""    loadWhCartReturns();
    adminLoadDrivers();
    loadWhCartDuty();""", """    loadWhCartReturns();
    wxdLoad();
    loadWhCartDuty();""")

# ---- golf cart first-time screen: the license step was removed from the page but the code
# still hid it, so the screen crashed for every new driver (before and after Acknowledge) ----
rep("""  document.getElementById('gc-ft-policy').style.display = '';
  document.getElementById('gc-ft-license').style.display = 'none';""", """  document.getElementById('gc-ft-policy').style.display = '';
  { const l = document.getElementById('gc-ft-license'); if (l) l.style.display = 'none'; }""")
rep("""    document.getElementById('gc-ft-license').style.display = 'none';
    document.getElementById('gc-ft-done').style.display = '';""", """    { const l = document.getElementById('gc-ft-license'); if (l) l.style.display = 'none'; }
    { const pl = document.getElementById('gc-ft-policy'); if (pl) pl.style.display = 'none'; }
    document.getElementById('gc-ft-done').style.display = '';""")

JS = r'''
// fix-187: golf cart access — one list, one tap. Same cart_drivers rows the key check reads
// (a driver row whose employee_id ends with the person's id). Remove = is_active false.
const WXD_ROLE = { warehouse_manager: 'Warehouse manager', warehouse_supervisor: 'Warehouse supervisor', warehouse_employee: 'Warehouse' };
function wxdCan() { const r = state.staffAccount && state.staffAccount.role; return ['warehouse_manager', 'warehouse_supervisor', 'manager', 'admin'].includes(r); }
function wxdOn(id) { id = String(id || ''); return !!id && (state._wxd && state._wxd.drv || []).some(d => d.is_active && String(d.employee_id || '').endsWith(id)); }
async function wxdLoad() {
  const el = document.getElementById('wxd-list'); if (!el) return;
  const [drv, team] = await Promise.all([
    sb('cart_drivers?order=name.asc&select=id,employee_id,name,is_active').catch(() => ({ _err: true })),
    sb('staff_accounts?is_active=eq.true&role=in.(warehouse_manager,warehouse_supervisor,warehouse_employee)&select=employee_id,name,role&order=name.asc').catch(() => ({ _err: true }))]);
  if (!Array.isArray(drv)) { el.innerHTML = '<div class="wxd-empty">Could not load the driver list. Tap Carts again to retry.</div>'; return; }
  state._wxd = { drv, team: Array.isArray(team) ? team.filter(p => p.employee_id && !/\((test|duplicate)/i.test(p.name || '')) : [], extra: (state._wxd && state._wxd.extra) || [] };
  wxdRender();
}
function wxdPeople() {
  const w = state._wxd || { drv: [], team: [], extra: [] }, seen = new Set(), out = [];
  w.team.forEach(p => { const id = String(p.employee_id); if (seen.has(id)) return; seen.add(id); out.push({ id, name: p.name || id, role: WXD_ROLE[p.role] || 'Staff', team: true }); });
  // drivers who are not on the warehouse team (e.g. food or event staff) still show while they can drive
  w.drv.filter(d => d.is_active).forEach(d => { const id = String(d.employee_id || ''); if (!id || seen.has(id) || out.some(p => id.endsWith(p.id) || p.id.endsWith(id))) return; seen.add(id); out.push({ id, name: d.name || id, role: 'Driver', team: false }); });
  return out;
}
function wxdMatch(p, q) { if (!q) return true; const hay = loginFold(p.name + ' ' + whDisp(p.name) + ' ' + p.id); return loginFold(q).split(/\s+/).filter(Boolean).every(x => hay.includes(x)); }
function wxdRender() {
  const el = document.getElementById('wxd-list'); if (!el || !state._wxd) return;
  const q = ((document.getElementById('wxd-q') || {}).value || '').trim();
  const all = wxdPeople(), rows = [];
  const row = (p, on) => { const i = rows.push(p) - 1;
    return '<div class="wxd-row"><div><b>' + escapeHtml(whDisp(p.name)) + (on ? '<span class="wxd-ok">Can drive</span>' : '') + '</b><small>' + escapeHtml(p.role) + ' · ID ' + escapeHtml(p.id) + '</small></div>' +
      '<button type="button" class="wxd-btn ' + (on ? 'rm' : 'give') + '" onclick="wxdSet(' + i + ',' + (!on) + ',this)">' + (on ? 'Remove' : 'Give access') + '</button></div>'; };
  const can = all.filter(p => wxdOn(p.id)), cant = all.filter(p => !wxdOn(p.id));
  const cnt = document.getElementById('wxd-count'); if (cnt) cnt.textContent = can.length + ' can drive';
  const fc = can.filter(p => wxdMatch(p, q)), fn = cant.filter(p => wxdMatch(p, q));
  const ids = new Set(all.map(p => p.id));
  const ex = q ? (state._wxd.extra || []).filter(p => !ids.has(p.id) && wxdMatch(p, q)) : [];
  let h = '';
  if (fn.length) h += '<div class="wxd-sec">No access yet · ' + fn.length + '</div>' + fn.map(p => row(p, false)).join('');
  if (fc.length) h += '<div class="wxd-sec">Can drive · ' + fc.length + '</div>' + fc.map(p => row(p, true)).join('');
  if (ex.length) h += '<div class="wxd-sec">Other people</div>' + ex.map(p => row(p, wxdOn(p.id))).join('');
  if (!h) h = '<div class="wxd-empty">' + (q.length >= 3 ? 'Searching everyone…' : (q ? 'Type 3 letters to search everyone.' : 'No one yet.')) + '</div>';
  state._wxdRows = rows; el.innerHTML = h;
}
let _wxdT = null;
function wxdSearch() {
  wxdRender(); clearTimeout(_wxdT);
  const q = ((document.getElementById('wxd-q') || {}).value || '').trim();
  if (q.length < 3) return;
  _wxdT = setTimeout(async () => {
    const digits = /^\d{3,}$/.test(q), w = q.split(/[\s,]+/).filter(Boolean).sort((a, b) => b.length - a.length)[0] || q, e = encodeURIComponent('*' + w.replace(/[*(),]/g, '') + '*');
    const [st, sc] = await Promise.all([
      sb('staff_accounts?is_active=eq.true&' + (digits ? 'employee_id=like.' : 'name=ilike.') + e + '&select=employee_id,name,role&limit=25').catch(() => []),
      sb('schedule?is_test=not.is.true&' + (digits ? 'employee_id=like.' : 'worker_name=ilike.') + e + '&select=employee_id,worker_name&order=event_date.desc&limit=60').catch(() => [])]);
    const now = ((document.getElementById('wxd-q') || {}).value || '').trim(); if (now !== q || !state._wxd) return;
    const m = new Map();
    (Array.isArray(st) ? st : []).forEach(p => { if (p.employee_id && !/\((test|duplicate)/i.test(p.name || '')) m.set(String(p.employee_id), { id: String(p.employee_id), name: p.name || '', role: WXD_ROLE[p.role] || String(p.role || 'Staff').replace(/_/g, ' '), team: false }); });
    (Array.isArray(sc) ? sc : []).forEach(p => { const id = String(p.employee_id || ''); if (id && !m.has(id)) m.set(id, { id, name: p.worker_name || id, role: 'On a schedule', team: false }); });
    state._wxd.extra = [...m.values()]; wxdRender();
  }, 350);
}
async function wxdSet(i, on, btn) {
  if (!wxdCan()) return toast('Not authorized', 'error');
  const p = (state._wxdRows || [])[i]; if (!p) return;
  if (!on && !(await confirmAction(whDisp(p.name) + ' will not be able to take a cart key. A key they already have can still be returned.', { title: 'Remove cart access?', confirmLabel: 'Remove', danger: true }))) return;
  if (btn) { btn.disabled = true; btn.textContent = 'Saving…'; }
  const drv = (state._wxd && state._wxd.drv) || [], hdr = { Prefer: 'return=minimal' };
  let bad = false;
  if (on) {
    const ex = drv.find(d => String(d.employee_id) === p.id);
    const r = ex ? await sb('cart_drivers?id=eq.' + ex.id, { method: 'PATCH', headers: hdr, body: JSON.stringify({ is_active: true }) })
                 : await sb('cart_drivers', { method: 'POST', headers: hdr, body: JSON.stringify({ employee_id: p.id, name: p.name, added_by: transferInitiatorName(), is_active: true }) });
    bad = !!(r && r._err);
  } else {
    const hit = drv.filter(d => d.is_active && (String(d.employee_id) === p.id || (p.id.length >= 6 && String(d.employee_id || '').endsWith(p.id))));
    for (const d of hit) { const r = await sb('cart_drivers?id=eq.' + d.id, { method: 'PATCH', headers: hdr, body: JSON.stringify({ is_active: false }) }); if (r && r._err) bad = true; }
  }
  if (bad) { toast('Could not save — check signal and try again', 'error'); if (btn) { btn.disabled = false; btn.textContent = on ? 'Give access' : 'Remove'; } return; }
  toast(on ? whDisp(p.name) + ' can drive carts now' : whDisp(p.name) + ' removed from cart drivers');
  await wxdLoad();
}
async function wxdAddById() {
  const idEl = document.getElementById('wh-adm-drv-id'), nmEl = document.getElementById('wh-adm-drv-name');
  const id = String((idEl && idEl.value) || '').trim(), name = String((nmEl && nmEl.value) || '').trim();
  if (!/^\d{5,}$/.test(id) || !name) return toast('Enter the full employee ID and a name', 'error');
  state._wxdRows = [{ id, name, role: 'Driver' }];
  await wxdSet(0, true, null);
  if (idEl) idEl.value = ''; if (nmEl) nmEl.value = '';
}
// warehouse: drop leftover emoji from text that has words in it (icon-only buttons keep theirs)
(function () {
  const strip = root => { if (!root) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { const v = n.nodeValue; LT_EMOJI.lastIndex = 0; if (!LT_EMOJI.test(v)) continue; LT_EMOJI.lastIndex = 0; const nv = v.replace(LT_EMOJI, ''); LT_EMOJI.lastIndex = 0; if (nv !== v && /[A-Za-z0-9]/.test(nv)) n.nodeValue = nv; } };
  const go = () => ['#screen-warehouse .content', '#screen-golfcart'].forEach(sel => { const el = document.querySelector(sel); if (!el) return; let q = false;
    new MutationObserver(() => { if (q) return; q = true; requestAnimationFrame(() => { try { strip(el); } finally { q = false; } }); }).observe(el, { childList: true, subtree: true, characterData: true }); strip(el); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
'''
k = t.index('function whBuildCartPane() {'); t = t[:k] + JS.lstrip('\n') + t[k:]

t2 = re.sub(r"BUILD_TAG = '2026-11-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-11-30-fix-187'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
