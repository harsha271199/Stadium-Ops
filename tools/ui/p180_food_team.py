"""fix-180: Food Safety Log + My Team = approved mockups (FoodSafety.dc.html, Team.dc.html). LOOK ONLY.
Same inputs, ids, save buttons and team actions (who-can-do-what rules untouched).
Food Safety: mockup header, pill tabs, clean range bar, each sanitizer reading card shows
In range / Too low / Too high / Not taken and turns red when out of range; corrective action
shows when out of range (or already filled). My Team: header refresh, count chips, compact
rows (initials, name, status, role · since) that open to show the same action buttons,
Add walk-in worker pinned at the bottom."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=22: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
CHEV_L = SV('<path d="M15 18l-6-6 6-6"/>')

CSS = r'''
  /* fix-180: shared sub-screen header for Food Safety + My Team */
  :is(#screen-food-safety,#screen-my-team) .page-header{background:var(--bg-card);border-bottom:1px solid var(--border);padding:14px 16px;gap:12px;align-items:center}
  :is(#screen-food-safety,#screen-my-team) .page-header .back-btn{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);display:flex;align-items:center;justify-content:center;font-size:0;padding:0}
  :is(#screen-food-safety,#screen-my-team) .page-header .back-btn::after{content:none;display:none}
  :is(#screen-food-safety,#screen-my-team) .page-header .back-btn svg{width:22px;height:22px}
  :is(#screen-food-safety,#screen-my-team) .page-header > div:nth-child(2){flex:1;min-width:0;display:flex;flex-direction:column-reverse}
  :is(#screen-food-safety,#screen-my-team) .page-title{font-size:22px;font-weight:800;line-height:1.15;color:var(--text)}
  :is(#screen-food-safety,#screen-my-team) .page-sub{font-size:13px;font-weight:700;color:#C8102E;margin:0 0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  [data-theme="dark"] :is(#screen-food-safety,#screen-my-team) .page-sub{color:#FF8A9A}
  :is(#screen-food-safety,#screen-my-team) .content{padding:16px;max-width:720px;margin:0 auto;width:100%;box-sizing:border-box}
  /* Food Safety */
  #screen-food-safety .fs-tab-bar{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;border:0;margin:0 0 14px;overflow:visible}
  #screen-food-safety .fs-tab{border:1px solid var(--border-strong);border-radius:12px;background:var(--bg-card);color:var(--text);font-size:14px;font-weight:800;text-align:center;padding:0 4px;min-height:44px;display:flex;align-items:center;justify-content:center;margin:0}
  #screen-food-safety .fs-tab.active{background:#16181D;border-color:#16181D;color:#fff}
  [data-theme="dark"] #screen-food-safety .fs-tab.active{background:#fff;border-color:#fff;color:#16181D}
  #screen-food-safety .ppm-chart{background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:16px;margin-bottom:12px}
  #screen-food-safety .ppm-chart > div:first-child{font-size:16px!important;font-weight:800!important}
  #screen-food-safety .ppm-bar{height:12px;border-radius:99px;background:linear-gradient(to right,#F6CDD3 0%,#F6CDD3 25%,#BFE3CB 25%,#BFE3CB 66.7%,#F6CDD3 66.7%,#F6CDD3 100%)}
  #screen-food-safety .ppm-needle{top:-4px!important;bottom:-4px!important;width:4px!important;border-radius:2px}
  #screen-food-safety .fs-legend{display:none!important}
  #screen-food-safety #ppm-status{font-size:14px!important;margin-top:8px!important}
  #screen-food-safety .fs-intro{display:none}
  #screen-food-safety .fs-unit-card{background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:16px;margin-bottom:12px}
  #screen-food-safety .fs-unit-card.fs-bad{border:2px solid #C8102E;padding:15px}
  #screen-food-safety .fs-unit-name{display:flex;justify-content:space-between;align-items:center;gap:8px;font-size:16px;font-weight:800;margin-bottom:12px}
  #screen-food-safety .fs-chip{font-size:13px;font-weight:800;padding:4px 10px;border-radius:99px;background:var(--bg-elevated);color:var(--text-2);white-space:nowrap}
  #screen-food-safety .fs-chip.ok{background:#E7F6EC;color:#15803D}
  #screen-food-safety .fs-chip.bad{background:#FDECEF;color:#9B0C24}
  [data-theme="dark"] #screen-food-safety .fs-chip.ok{background:rgba(22,163,74,.2);color:#6EE7A0}
  [data-theme="dark"] #screen-food-safety .fs-chip.bad{background:rgba(200,16,46,.2);color:#FF8A9A}
  #screen-food-safety .fs-label{font-size:13px;font-weight:700;text-transform:none;letter-spacing:0;color:var(--text-2);margin-bottom:6px}
  #screen-food-safety .fs-row{gap:10px}
  #screen-food-safety .fs-unit-card .form-input,#screen-food-safety .fs-temp-input{min-height:50px;border-radius:12px;font-size:17px!important;font-weight:600;text-align:left;padding:0 14px;box-sizing:border-box}
  #screen-food-safety .fs-ca{margin-top:10px}
  #screen-food-safety .fs-ca .fs-label{color:#9B0C24}
  #screen-food-safety .fs-unit-card.fs-ca-hide .fs-ca{display:none}
  #screen-food-safety .fs-add-btn{border-radius:14px;min-height:52px;font-weight:800}
  #screen-food-safety .btn-primary{min-height:54px;border-radius:14px;font-size:17px;font-weight:800;box-shadow:none}
  /* My Team */
  #screen-my-team .mt-refresh{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);display:flex;align-items:center;justify-content:center;cursor:pointer;margin-left:auto}
  #screen-my-team #my-team-progress{display:none!important}
  #screen-my-team #my-team-stand-select{min-height:48px;border-radius:12px;font-size:16px;font-weight:700}
  #screen-my-team #my-team-search{min-height:48px;border-radius:12px;font-size:16px;margin-bottom:10px!important}
  #screen-my-team #my-team-filters{display:flex;flex-wrap:wrap;gap:8px}
  #screen-my-team #my-team-filters .chip{margin:0;min-height:40px;border-radius:99px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-size:14px;font-weight:800;padding:0 14px}
  #screen-my-team #my-team-filters .chip.selected{background:#16181D;border-color:#16181D;color:#fff}
  [data-theme="dark"] #screen-my-team #my-team-filters .chip.selected{background:#fff;border-color:#fff;color:#16181D}
  #screen-my-team .bc-stats-bar{display:none}
  #screen-my-team .leadership-team-toolbar{position:fixed;left:0;right:0;bottom:0;z-index:40;background:var(--bg-card);border-top:1px solid var(--border);padding:10px 16px calc(10px + env(safe-area-inset-bottom));display:block;margin:0}
  #screen-my-team .leadership-team-toolbar .btn-ghost{display:none}
  #screen-my-team .leadership-team-toolbar .btn-primary{width:100%;max-width:688px;display:flex;margin:0 auto;min-height:54px;border-radius:14px;font-size:17px;font-weight:800;box-shadow:none;align-items:center;justify-content:center}
  #screen-my-team #my-team-list{padding-bottom:90px}
  body:has(#screen-my-team.active) .float-contact{bottom:calc(92px + env(safe-area-inset-bottom))!important}
  body:has(#screen-my-team.active) #conn-indicator{top:auto!important;bottom:calc(env(safe-area-inset-bottom) + 96px)!important;left:12px!important;right:auto!important}
  #screen-my-team .prem-loc-group{border:0;background:none;padding:0}
  #screen-my-team .mt-card{border:1px solid var(--border)!important;border-radius:16px;padding:0;box-shadow:none;margin:0 0 10px;overflow:hidden}
  #screen-my-team .mt-top{padding:12px 14px;cursor:pointer;min-height:48px}
  #screen-my-team .mt-av{width:44px;height:44px;flex:0 0 44px;font-size:15px;font-weight:800;background:#E7F6EC!important;color:#15803D}
  #screen-my-team .st-break .mt-av{background:#E6EDFB!important;color:#163E91}
  #screen-my-team .st-scheduled .mt-av{background:#FEF3C7!important;color:#8A4205}
  #screen-my-team .st-absent .mt-av{background:#FDECEF!important;color:#9B0C24}
  #screen-my-team .st-left .mt-av{background:var(--bg-elevated)!important;color:var(--text-2)}
  #screen-my-team .mt-name{font-size:17px;font-weight:800}
  #screen-my-team .mt-sub{display:flex;align-items:center;gap:8px;margin-top:4px;flex-wrap:wrap}
  #screen-my-team .mt-sub .mt-pill{font-size:12px;font-weight:800;border-radius:6px;padding:2px 8px}
  #screen-my-team .mt-sub .mt-meta{font-size:13px;color:var(--text-2);margin:0}
  #screen-my-team .mt-chev{margin-left:auto;color:var(--text-2);transition:transform .2s;flex:none}
  #screen-my-team .mt-card.open .mt-chev{transform:rotate(180deg)}
  #screen-my-team .mt-more{display:none;border-top:1px solid var(--border);padding:12px 14px}
  #screen-my-team .mt-card.open .mt-more{display:block}
  #screen-my-team .mt-more .mt-times{margin:0 0 10px}
  #screen-my-team .mt-more .mt-acts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0}
  #screen-my-team .mt-more .mt-btn{height:auto;min-height:48px;border-radius:12px;justify-content:center;font-size:15px;font-weight:800;flex:none;width:100%;margin:0;white-space:normal;text-align:center;line-height:1.2}
  #screen-my-team .mt-more .mt-btn.neg{background:#FDECEF;border-color:#F6CDD3;color:#9B0C24}
  [data-theme="dark"] #screen-my-team .mt-more .mt-btn.neg{background:rgba(200,16,46,.18);color:#FF8A9A}
  #screen-my-team .mt-more > div[style*="padding:0 12px"]{padding:10px 0 0!important}
  #screen-my-team .mt-more [id^="fb-form-"]{padding:10px 0 0!important;border:0!important}
  #screen-my-team .mt-ro{font-size:13px;color:var(--text-2);font-weight:700}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# ---------- Food Safety markup ----------
a = t.index('<div class="screen" id="screen-food-safety">'); b = t.index('<!-- ============ PHOTO CHECK-IN', a)
blk = t[a:b]
def brep(old, new, cnt=1):
    global blk
    n = blk.count(old)
    if n != cnt: raise SystemExit(f'fs anchor count {n}: {old[:80]!r}')
    blk = blk.replace(old, new)
brep('onclick="exitFoodSafety()">←</div>', 'onclick="exitFoodSafety()">' + CHEV_L + '</div>')
brep('<div class="page-title">🌡️ Food Safety Log</div>', '<div class="page-title">Food Safety Log</div>')
brep(">🧴 Sanitizer</div>", ">Sanitizer</div>"); brep(">❄️ Fridge/Freezer</div>", ">Fridge</div>")
brep(">🍗 Cooking</div>", ">Cooking</div>"); brep(">🥡 Holding</div>", ">Holding</div>")
brep('<div style="font-size:13px;font-weight:700;margin-bottom:6px">Sanitizer Concentration Chart</div>', '<div style="font-size:13px;font-weight:700;margin-bottom:6px">Sanitizer concentration</div>')
brep('<div style="display:flex;margin-top:2px;font-size:10px">', '<div class="fs-legend" style="display:flex;margin-top:2px;font-size:10px">')
brep('<div style="font-size:13px;font-weight:700;margin-bottom:10px">Three readings per game day:</div>', '<div class="fs-intro" style="font-size:13px;font-weight:700;margin-bottom:10px">Three readings per game day:</div>')
for slot, old, new in [('setup', '🌅 Set Up (before opening)', 'Set up · before opening'), ('mid', '☀️ Mid-day (halftime)', 'Mid-day · halftime'), ('close', '🌙 Close (end of game)', 'Close · end of game')]:
    brep('<div class="fs-unit-card">\n          <div class="fs-unit-name">' + old + '</div>',
         '<div class="fs-unit-card fs-ca-hide" id="san-' + slot + '-card">\n          <div class="fs-unit-name"><span>' + new + '</span><span class="fs-chip" id="san-' + slot + '-chip">Not taken</span></div>')
    brep('<div><div class="fs-label">Corrective Action (if needed)</div><input class="form-input" type="text" id="san-' + slot + '-ca"',
         '<div class="fs-ca"><div class="fs-label">Corrective action (required when out of range)</div><input class="form-input" type="text" id="san-' + slot + '-ca" oninput="fsCardMark(\'' + slot + '\')"')
brep('placeholder="—" oninput="updatePpmChart(', 'placeholder="e.g. 200" oninput="updatePpmChart(', 3)
t = t[:a] + blk + t[b:]
rep("""    if (input) { input.className = 'fs-temp-input'; }
    if (status) { status.textContent = 'Enter a reading to check'; status.style.color = 'var(--text-2)'; }
  }
}""", """    if (input) { input.className = 'fs-temp-input'; }
    if (status) { status.textContent = 'Enter a reading to check'; status.style.color = 'var(--text-2)'; }
  }
  fsCardMark(slot);
}
// fix-180: reading card chip + red border (display only, same range as the chart above)
function fsCardMark(slot) {
  const inp = document.getElementById('san-' + slot + '-ppm'), card = document.getElementById('san-' + slot + '-card'), chip = document.getElementById('san-' + slot + '-chip');
  if (!inp || !card || !chip) return;
  const raw = String(inp.value || '').trim(), ppm = parseFloat(raw), ca = document.getElementById('san-' + slot + '-ca');
  const has = raw !== '' && !isNaN(ppm), ok = has && ppm >= 150 && ppm <= 400;
  chip.textContent = !has ? 'Not taken' : ok ? 'In range' : ppm < 150 ? 'Too low' : 'Too high';
  chip.className = 'fs-chip' + (!has ? '' : ok ? ' ok' : ' bad');
  card.classList.toggle('fs-bad', has && !ok);
  card.classList.toggle('fs-ca-hide', !(has && !ok) && !(ca && ca.value.trim()));
}""")

# ---------- My Team ----------
a = t.index('<div class="screen" id="screen-my-team">')
seg = t[a:a + 600]
old_h = '''    <div class="back-btn" role="button" tabindex="0" aria-label="Back" onclick="reqScreenBack()">←</div>
    <div><div class="page-title">Team</div><div class="page-sub" id="my-team-sub">—</div></div>
  </div>'''
if old_h not in seg: raise SystemExit('team header')
t = t[:a] + seg.replace(old_h, '''    <div class="back-btn" role="button" tabindex="0" aria-label="Back" onclick="reqScreenBack()">''' + CHEV_L + '''</div>
    <div><div class="page-title">My Team</div><div class="page-sub" id="my-team-sub">—</div></div>
    <button type="button" class="mt-refresh" aria-label="Refresh team" onclick="leadershipRefreshCurrentTeam()">''' + SV('<path d="M20 11a8 8 0 1 0-2.3 5.7M20 4v7h-7"/>', 20) + '''</button>
  </div>''', 1) + t[a + 600:]
rep('''<input class="form-input" type="text" id="my-team-search" placeholder="🔍 Find a person…"''', '''<input class="form-input" type="text" id="my-team-search" placeholder="Find a person"''')
rep("""  html += anyRowShown
    ? '<div class="prem-loc-group open">' + rowsHtml + '</div>'
    : '<div style="font-size:11px;color:var(--text-3);padding:10px 0">No one matches — clear the search or filter.</div>';
  c.innerHTML = html;
}""", """  html += anyRowShown
    ? '<div class="prem-loc-group open">' + rowsHtml + '</div>'
    : '<div style="font-size:11px;color:var(--text-3);padding:10px 0">No one matches — clear the search or filter.</div>';
  c.innerHTML = html;
  mtDecorate({all: visibleTeam.length, working: active.length, break: onBreak.length, pending: pending.length, absent: absent.length});
}
// fix-180: My Team look (mockup). Moves the SAME buttons into a row that opens on tap.
function mtDecorate(counts) {
  const lbl = {all: 'All', working: 'Working', break: 'On break', pending: 'Not arrived', absent: 'Absent'};
  document.querySelectorAll('#my-team-filters .chip').forEach(ch => { const f = ch.dataset.f; if (lbl[f]) ch.textContent = lbl[f] + ' ' + (counts[f] || 0); });
  state._mtOpen = state._mtOpen || {};
  const tm = x => x ? new Date(x).toLocaleTimeString('en-US', {hour: 'numeric', minute: '2-digit'}) : '';
  document.querySelectorAll('#my-team-list .mt-card').forEach(card => {
    const i = +String(card.id).replace('my-team-row-', ''), w = (state._team || [])[i]; if (!w) return;
    const top = card.querySelector('.mt-top'), info = card.querySelector('.mt-info'), pill = card.querySelector('.mt-pill'), meta = card.querySelector('.mt-meta');
    if (info && pill && meta) { const sub = document.createElement('div'); sub.className = 'mt-sub'; sub.appendChild(pill); sub.appendChild(meta); info.appendChild(sub);
      const role = String(w.role || '').replace(/^Concession\\s+/i, '').replace(/^Student Worker.*$/i, 'Student');
      meta.textContent = role + (w.inAt ? ' · since ' + tm(w.inAt) : w.isNpo ? ' · NPO roster' : (w.startTime ? ' · ' + w.startTime + '–' + (w.endTime || '') : '')); }
    const more = document.createElement('div'); more.className = 'mt-more';
    [card.querySelector('.mt-times'), card.querySelector('.mt-acts')].forEach(x => { if (x) more.appendChild(x); });
    let n = card.nextElementSibling;
    while (n && !n.classList.contains('mt-card')) { const nx = n.nextElementSibling; if (/View only/.test(n.textContent) && !n.id) n.classList.add('mt-ro'); more.appendChild(n); n = nx; }
    if (!more.children.length) return;
    card.appendChild(more);
    if (top) { top.insertAdjacentHTML('beforeend', '<span class="mt-chev">""" + SV('<path d="M6 9l6 6 6-6"/>', 20).replace('"', '\\"') + """</span>');
      top.setAttribute('role', 'button'); top.setAttribute('aria-expanded', state._mtOpen[w.empId || w.name] ? 'true' : 'false');
      top.onclick = () => { const k = w.empId || w.name, o = !card.classList.contains('open'); card.classList.toggle('open', o); state._mtOpen[k] = o; top.setAttribute('aria-expanded', o ? 'true' : 'false'); }; }
    if (state._mtOpen[w.empId || w.name]) card.classList.add('open');
  });
}""")
rep("""function toggleFb(i) {
  const f = document.getElementById('fb-form-' + i);""", """function toggleFb(i) {
  { const r = document.getElementById('my-team-row-' + i); if (r) r.classList.add('open'); }
  const f = document.getElementById('fb-form-' + i);""")
t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-1\d\d'", "BUILD_TAG = '2026-11-28-fix-180'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
