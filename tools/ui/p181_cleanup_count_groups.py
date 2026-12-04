"""fix-181: user feedback round.
1. Quiet for now: no Add-to-Home-Screen banner, no automatic "Game-day alerts" / contacts pop-up after sign-in (bell button
   still opens it) and the floating chat/contacts button is hidden. One switch: UI_QUIET.
2. Report an app problem: only "Something broke" and "Idea".
3. Requests: Stand Leads no longer see "My Stand · Requests today" (same list as Open now).
4. Home: small note that some screens still use the old look (can be closed).
5. Count screen (look only): items shown in the mockup's sections — Beer & seltzer, Soda & water,
   Food, Cups/BIB/CO2, Supplies (+ Add-ons) — one open at a time, each with "All 14 counted";
   each line shows "Expected 13 · +11 check" as you type. Item order inside a section is the
   sheet order; what is saved and the Yellow Dog download/copy-paste order are unchanged
   (they read the stand sheet's sort_order, not the screen)."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=20: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

CSS = r'''
  /* fix-181 */
  body.ui-quiet #float-contact-btn{display:none!important}
  body.ui-quiet #install-banner{display:none!important}
  #lh-wip{display:flex;align-items:flex-start;gap:10px;background:#FFF8E6;border:1px solid #F5D58A;color:#6B4A00;border-radius:14px;padding:12px 14px;margin:12px 16px 0;font-size:14px;line-height:1.35}
  [data-theme="dark"] #lh-wip{background:rgba(245,158,11,.12);border-color:rgba(245,158,11,.35);color:#F7C58A}
  #lh-wip b{display:block;font-size:15px}
  #lh-wip button{margin-left:auto;flex:none;width:36px;height:36px;border-radius:10px;border:0;background:transparent;color:inherit;font-size:20px;cursor:pointer}
  #screen-inventory .iv-grp{margin:0 0 10px}
  #screen-inventory .iv-grp .inv-cat-header{display:flex!important;align-items:center;gap:12px;cursor:pointer;position:static!important;margin:0 0 8px!important}
  #screen-inventory .iv-gi{width:40px;height:40px;min-width:40px;border-radius:12px;background:var(--bg-elevated);color:var(--text-2);display:flex;align-items:center;justify-content:center}
  #screen-inventory .iv-grp.done .iv-gi{background:#16A34A;color:#fff}
  #screen-inventory .iv-gt{flex:1;min-width:0}
  #screen-inventory .iv-gt b{display:block;font-size:16px}
  #screen-inventory .iv-gs{font-size:13px;font-weight:700;color:var(--text-2)}
  #screen-inventory .iv-grp.done .iv-gs{color:#15803D}
  [data-theme="dark"] #screen-inventory .iv-grp.done .iv-gs{color:#6EE7A0}
  #screen-inventory .iv-gc{color:var(--text-2);transition:transform .2s}
  #screen-inventory .iv-grp:not(.closed) .iv-gc{transform:rotate(180deg)}
  #screen-inventory .iv-grp:not(.closed) > .inv-cat-header{border-color:#17663A!important;border-width:2px!important}
  #inv-items-list:not(.iv-searching):not(.inv-blank-only) .iv-grp.closed .inv-item-card{display:none!important}
  #screen-inventory .iv-exp{display:block;font-size:13px;font-weight:700;margin-top:3px;color:#A15C07}
  #screen-inventory .iv-exp.ok{color:#15803D}
  [data-theme="dark"] #screen-inventory .iv-exp{color:#F7C58A}
  [data-theme="dark"] #screen-inventory .iv-exp.ok{color:#6EE7A0}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# 1. quiet switch
rep("function stadiumDay() {", "// fix-181: set to false to bring back the automatic alerts/contacts pop-ups and the chat button.\nconst UI_QUIET = true;\nif (UI_QUIET) { try { document.addEventListener('DOMContentLoaded', () => document.body.classList.add('ui-quiet')); if (document.body) document.body.classList.add('ui-quiet'); } catch (e) {} }\nfunction stadiumDay() {")
rep("""  if (seen) return;
  try { localStorage.setItem(key, '1'); } catch (e) {}
  setTimeout(() => showAlertsSetup(false), 1200);""", """  if (seen) return;
  if (UI_QUIET) return;
  try { localStorage.setItem(key, '1'); } catch (e) {}
  setTimeout(() => showAlertsSetup(false), 1200);""")
rep("""function maybeShowContactPopup() {
  if (!_contacts.length || !_contacts.some(c=>c.phone)) return;""", """function maybeShowContactPopup() {
  if (UI_QUIET) return;
  if (!_contacts.length || !_contacts.some(c=>c.phone)) return;""")
# 2. problem kinds
rep("const kinds = ['Something broke', 'Too slow', 'Confusing', 'Idea'];", "const kinds = ['Something broke', 'Idea'];")
# 3. lead: no duplicate list row
rep("    exBtn.style.display=(leadership||standLeader)?'':'none';",
    "    exBtn.style.display=(leadership||standLeader)?'':'none';\n    if(!leadership&&state.user&&state.user.role==='lead'&&!isLimitedAreaLead())exBtn.style.display='none'; // fix-181: Open now shows the same list")
# 4. home note
rep("function lhHeader(u) {", """function lhWip() {
  let seen = false; try { seen = localStorage.getItem('lh_wip_closed_v1') === '1'; } catch (e) {}
  const top = document.getElementById('lh-top'); if (!top || seen || document.getElementById('lh-wip')) return;
  top.insertAdjacentHTML('afterend', '<div id="lh-wip" role="note"><span><b>New look, still updating</b>Some screens still have the old look while we finish them. Everything works the same.</span><button type="button" aria-label="Close" onclick="try{localStorage.setItem(\\'lh_wip_closed_v1\\',\\'1\\')}catch(e){};this.parentNode.remove()">×</button></div>');
}
function lhHeader(u) {
  lhWip();""")

# 5. Count sections (display only)
rep("""  let html = '';
  let lastCat = null;""", """  let html = '';
  let lastCat = null;
  const ivG = {};""")
rep("""    const cat = invSectionOf(item);
    if (cat !== lastCat) {""", """    const cat = invSectionOf(item);
    const grp = ivGroupOf(item), ivStart = html.length;
    if (false) {""")
rep("""html += '<div class="card inv-item-card inv-row" data-search="' + escapeAttr((item.itemName||'').toLowerCase()) + '" data-cat="' + escapeAttr(cat) + '">';""",
    """html += '<div class="card inv-item-card inv-row" data-search="' + escapeAttr((item.itemName||'').toLowerCase()) + '" data-cat="' + escapeAttr(grp) + '">';""")
rep("""    html += '</div>';
  });
  document.getElementById('inv-items-list').innerHTML = html;""", """    html += '</div>';
    (ivG[grp] = ivG[grp] || []).push(html.slice(ivStart)); html = html.slice(0, ivStart);
  });
  html += IV_GROUPS.filter(g => ivG[g]).map(g => '<div class="iv-grp closed" data-grp="' + escapeAttr(g) + '"><div class="inv-cat-header" data-cat="' + escapeAttr(g) + '" role="button" tabindex="0" onclick="ivToggleGroup(this.parentNode.dataset.grp)"><span class="iv-gi"><span class="iv-gn">' + ivG[g].length + '</span></span><span class="iv-gt"><b>' + escapeHtml(g) + '</b><span class="iv-gs"></span></span><span class="iv-gc">""" + SV('<path d="M6 9l6 6 6-6"/>').replace("'", "\\'") + """</span></div>' + ivG[g].join('') + '</div>').join('');
  state.ivOpenGrp = '__auto__';
  document.getElementById('inv-items-list').innerHTML = html;""")
rep("""function filterInvItems(term) {
  const q = (term || '').trim().toLowerCase();""", """function filterInvItems(term) {
  const q = (term || '').trim().toLowerCase();
  { const l = document.getElementById('inv-items-list'); if (l) l.classList.toggle('iv-searching', !!q); }""")
# Next blank / keyboard Next follow the screen order and open the section they land in
m = re.search(r"function invJumpNextBlank\(\) \{\n.*?\n\}\n", t, re.S)
if not m or 'findIndex' not in m.group(0): raise SystemExit('invJumpNextBlank')
t = t[:m.start()] + """function invJumpNextBlank() {
  const field = state.invPhase === 'Count In' ? 'countIn' : 'countOut';
  const search = document.getElementById('inv-search'); if (search && search.value) { search.value = ''; filterInvItems(''); }
  const inp = [...document.querySelectorAll('#inv-items-list input[data-field="' + field + '"]')].find(x => { const it = (state.invItems || [])[+x.dataset.invIdx]; return it && !it.isAddon && x.value.trim() === ''; });
  if (inp) { ivOpenGroupOf(inp); try { inp.scrollIntoView({behavior:'smooth', block:'center'}); inp.focus(); } catch (e) {} }
}
""" + t[m.end():]
rep("""  const nx = blankOnly ? (rest.find(x => x.value.trim() === '') || null) : rest[0];
  if (nx) {""", """  let nx = blankOnly ? (rest.find(x => x.value.trim() === '') || null) : rest[0];
  if (!nx) { const every = [...document.querySelectorAll('#inv-items-list input.inv-num:not(.inv-num-sm)')].filter(x => { const c = x.closest('.inv-item-card'); return c && c.style.display !== 'none'; });
    const r2 = every.slice(every.indexOf(fromInp) + 1); nx = blankOnly ? (r2.find(x => x.value.trim() === '') || null) : (r2[0] || null); if (nx) ivOpenGroupOf(nx); }
  if (nx) {""")
# header bars + section lines now follow the screen sections
rep("""  if (segs) segs.innerHTML = sec ? ['CHARGEABLES', 'NON-CHARGEABLES', 'SUPPLIES'].filter(k => sec[k]).map(k => '<i title="' + k + '"><b style="width:' + Math.round(sec[k].d / sec[k].t * 100) + '%"></b></i>').join('') : '';""",
    """  const gs = ivGroupStats(phase);
  if (segs) segs.innerHTML = sec ? gs.filter(g => g.t).map(g => '<i title="' + escapeAttr(g.g) + '"><b style="width:' + Math.round(g.d / g.t * 100) + '%"></b></i>').join('') : '';
  ivPaintGroups(gs, phase);""")
JS = r'''
// ── fix-181: Count screen sections (display only; saving and Yellow Dog order unchanged) ──
const IV_GROUPS = ['Beer & seltzer', 'Soda & water', 'Food', 'Cups, BIB & CO2', 'Supplies', 'Add-ons (optional)'];
function ivGroupOf(item) {
  if (item.isAddon || item.is_addon) return 'Add-ons (optional)';
  const x = String(item.itemName || '').toLowerCase();
  if (/beer|seltzer|lager|\bale\b|\bipa\b|cider|claw|truly|wine|cocktail|liquor|vodka|tequila|whiskey|bourbon|\brum\b|margarita|mimosa|stout|19\.2\s*oz|devils halo/.test(x)) return 'Beer & seltzer';
  if (/^bag\b|janitorial|glove|soap|napkin|towel|liner|foil|wrap|sanit|deposit|apron|hairnet|wipe/.test(x)) return 'Supplies';
  if (/candy|cheese|chip|popcorn|peanut|pretzel|hot ?dog|sausage|brat|\bbun\b|nacho|ketchup|mustard|relish|jalape|pepper|pickle|onion|sno blast|ice cream|cookie|churro|pizza|chicken|tender|burger|fries|\bdog\b|m&m|mike and ike|skittles|sour patch|bread/.test(x)) return 'Food';
  if (/\bcups?\b|\blids?\b|\bbib\b|co2|straw|bucket|tray|boat|souvenir|whirley|container/.test(x)) return 'Cups, BIB & CO2';
  if (/soda|water|pepsi|\bdew\b|gatorade|\btea\b|juice|celsius|energy|bubly|starry|lemonade|coke|sprite|bottled|bottle|powerade|aquafina/.test(x)) return 'Soda & water';
  const s = invSectionOf(item);
  return s === 'SUPPLIES' ? 'Supplies' : s === 'NON-CHARGEABLES' ? 'Cups, BIB & CO2' : 'Food';
}
function ivGroupStats(phase) {
  const field = phase === 'Count In' ? 'countIn' : phase === 'Count Out' ? 'countOut' : '';
  return [...document.querySelectorAll('#inv-items-list .iv-grp')].map(el => {
    let tt = 0, d = 0;
    if (field) el.querySelectorAll('input[data-field="' + field + '"]').forEach(inp => { const it = (state.invItems || [])[+inp.dataset.invIdx]; if (!it || it.isAddon) return; tt++; const v = inp.value.trim(); if (v !== '' && !isNaN(Number(v)) && Number(v) >= 0) d++; });
    return { el, g: el.dataset.grp, t: tt, d };
  });
}
function ivPaintGroups(gs, phase) {
  if (state.ivOpenGrp === '__auto__') { const f = gs.find(g => g.t && g.d < g.t) || gs[0]; state.ivOpenGrp = f ? f.g : null; }
  gs.forEach(g => {
    const s = g.el.querySelector('.iv-gs'), n = g.el.querySelector('.iv-gi'), done = g.t > 0 && g.d === g.t;
    g.el.classList.toggle('done', done); g.el.classList.toggle('closed', g.g !== state.ivOpenGrp);
    if (s) s.textContent = !g.t ? g.el.querySelectorAll('.inv-item-card').length + ' items' : done ? 'All ' + g.t + ' counted' : (g.t - g.d) + ' left of ' + g.t;
    if (n) n.innerHTML = done ? '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>' : String(g.t || g.el.querySelectorAll('.inv-item-card').length);
  });
  if (phase === 'Count In' || phase === 'Count Out') document.querySelectorAll('#inv-items-list input[data-field="' + (phase === 'Count In' ? 'countIn' : 'countOut') + '"]').forEach(inp => {
    const i = +inp.dataset.invIdx, it = (state.invItems || [])[i]; if (!it) return;
    const card = inp.closest('.inv-item-card'), nm = card && card.querySelector('.inv-row-name'); if (!nm) return;
    let ex = nm.querySelector('.iv-exp'); const v = inp.value.trim();
    const known = phase === 'Count In' ? (it.expStart !== '' && it.expStart != null && !it._fromCountIn) : !!state._invExpOutMap;
    if (!v || isNaN(Number(v)) || !known) { if (ex) ex.remove(); return; }
    const e = invExpectedFor(i), diff = Math.round((Number(v) - e) * 100) / 100;
    if (!ex) { ex = document.createElement('span'); ex.className = 'iv-exp'; nm.appendChild(ex); }
    ex.className = 'iv-exp' + (diff === 0 ? ' ok' : ''); ex.textContent = diff === 0 ? 'Matches expected ' + e : 'Expected ' + e + ' · ' + (diff > 0 ? '+' : '') + diff + ' check';
  });
}
function ivToggleGroup(g) { state.ivOpenGrp = state.ivOpenGrp === g ? null : g; ivPaintGroups(ivGroupStats(state.invPhase), state.invPhase); }
function ivOpenGroupOf(el) { const g = el && el.closest('.iv-grp'); if (g && g.dataset.grp !== state.ivOpenGrp) { state.ivOpenGrp = g.dataset.grp; ivPaintGroups(ivGroupStats(state.invPhase), state.invPhase); } }
'''
rep("// ── fix-179: Count screen look (mockup).", JS + "// ── fix-179: Count screen look (mockup).")
t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-1\d\d'", "BUILD_TAG = '2026-11-28-fix-181'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
