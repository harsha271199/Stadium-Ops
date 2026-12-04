"""fix-189: Premium = PremiumEmp / PremiumMgr / Bottles mockups (look only).
- Premium home: "Premium / Hi <first name>" header (room for the iPhone clock), dark-brown game-day
  card, white Bottle Tracker card with live open / sold-today chips, Check-ins card with counts on
  the filter chips, green+red progress, cream location groups, square check / cross buttons.
  Employee: "Your location today" + "Also covering" list.
- Bottle Tracker: back-chevron header with room for the iPhone clock (Close used to sit under the
  clock), pill tabs, dark "Tap to scan the barcode" tile, brown accents.
  Scanner + read-number camera: Done / top bar clear of the iPhone home bar and clock.
- Unchanged on purpose: roll colours (Pink/Green chips), the pink "Read number" button and frame,
  the scanner, label/QR printing, every save / outbox / offline queue, sell access, CSV/PDF."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=20: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I_BACK = SV('<path d="M15 18l-6-6 6-6"/>', 22)
I_CAL = SV('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>', 22)
I_BOTTLE = SV('<path d="M10 2h4v3l1 2v13a2 2 0 0 1-2 2h-2a2 2 0 0 1-2-2V7l1-2z"/><path d="M9 12h6"/>', 24)
I_CHEV = SV('<path d="M9 18l6-6-6-6"/>', 20)
I_PLUS = SV('<path d="M12 5v14M5 12h14"/>', 20)
I_SCAN = SV('<path d="M4 7V4h3M17 4h3v3M20 17v3h-3M7 20H4v-3M7 12h10"/>', 26)
I_MOON = SV('<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>')
I_OUT = SV('<path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3"/><path d="M10 17l-5-5 5-5M5 12h11"/>')

CSS = r'''
  /* fix-189: Premium look */
  :root{--pm-br:#6B4E16;--pm-gold:#F4C97A;--pm-cream:#FBF1DE;--pm-dark:#2A2218;--pm-ok:#1B6B3A;--pm-bad:#8E0E22}
  [data-theme="dark"]{--pm-br:#F4C97A;--pm-cream:rgba(244,201,122,.12)}
  #screen-premium .brand-header,#screen-premium #prem-role-summary{display:none!important}
  #pm-top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:calc(env(safe-area-inset-top) + 14px) 16px 14px;background:var(--bg-card);border-bottom:1px solid var(--border);position:sticky;top:0;z-index:40}
  #pm-top .pm-k{font-size:13px;font-weight:700;color:var(--pm-br)}
  #pm-top .pm-t{font-size:20px;font-weight:800;line-height:1.15;color:var(--text)}
  #pm-top .pm-r{display:flex;gap:8px}
  body:has(#screen-premium.active) #conn-indicator{right:124px!important}
  #pm-top .pm-ib{width:44px;height:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);display:flex;align-items:center;justify-content:center;padding:0;cursor:pointer}
  #screen-premium .content{padding:16px;max-width:760px;margin:0 auto;width:100%;box-sizing:border-box}
  #prem-gameday.gameday-banner{background:var(--pm-dark)!important;border:0!important;border-radius:18px!important;padding:14px!important;color:#fff;box-shadow:none!important}
  #prem-gameday .pm-gd{display:flex;align-items:center;gap:12px}
  #prem-gameday .pm-gd-ic{width:44px;height:44px;min-width:44px;border-radius:12px;background:rgba(244,201,122,.16);color:var(--pm-gold);display:flex;align-items:center;justify-content:center}
  #prem-gameday .pm-gd-k{font-size:12px;font-weight:700;color:var(--pm-gold)}
  #prem-gameday #prem-gameday-title{font-size:17px;font-weight:800;color:#fff;margin:1px 0 2px}
  #prem-gameday #prem-gameday-lines{font-size:13px;color:rgba(255,255,255,.85);line-height:1.4}
  #prem-gameday .pm-gd-btn{margin-left:auto;background:var(--pm-gold);color:#2A2218;border-radius:12px;padding:10px 14px;font-weight:800;font-size:14px;white-space:nowrap}
  #prem-bottles-btn.pm-bt{display:flex;align-items:center;gap:14px;width:100%;text-align:left;background:var(--bg-card)!important;border:1px solid var(--border)!important;border-radius:18px!important;padding:16px!important;box-shadow:none!important;color:var(--text);font-family:inherit;cursor:pointer;margin-bottom:12px}
  #prem-bottles-btn .pm-bt-ic{width:52px;height:52px;min-width:52px;border-radius:14px;background:var(--pm-cream);color:var(--pm-br);display:flex;align-items:center;justify-content:center}
  #prem-bottles-btn .pm-bt-t{font-size:17px;font-weight:800}
  #prem-bottles-btn .pm-bt-s{font-size:13px;color:var(--text-2);margin-top:2px;line-height:1.35}
  #prem-bottles-btn .pm-bt-chev{margin-left:auto;color:var(--text-2)}
  .pm-chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
  .pm-chip{font-size:12px;font-weight:800;border-radius:999px;padding:3px 9px;background:var(--pm-cream);color:var(--pm-br)}
  .pm-chip.ok{background:#E8F5EC;color:#166534}
  [data-theme="dark"] .pm-chip.ok{background:rgba(74,222,128,.14);color:#86EFAC}
  #prem-checkin-card.card{border-radius:18px;border:1px solid var(--border);box-shadow:none;padding:16px!important}
  .pm-ck-h{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}
  .pm-ck-h b{display:block;font-size:18px;font-weight:800}
  #prem-checkin-summary.prem-progress-label{font-size:13px;color:var(--text-2);font-weight:600}
  .pm-ck-h .prem-export-btn{min-height:40px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-weight:800;font-size:14px;padding:0 12px;box-shadow:none}
  #prem-checkin-progress.prem-progress{display:flex;height:8px;border-radius:999px;background:var(--bg-elevated);overflow:hidden;margin:12px 0}
  #prem-checkin-progress .prem-progress-bar{background:#16A34A!important;border-radius:0!important;height:100%}
  #pm-prog-abs{background:#C8102E;height:100%;width:0}
  #prem-checkin-filters{gap:8px;flex-wrap:wrap}
  #prem-checkin-filters .chip{border-radius:999px;min-height:40px;font-weight:800;font-size:14px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);margin:0}
  #prem-checkin-filters .chip.selected{background:#16181D;border-color:#16181D;color:#fff}
  [data-theme="dark"] #prem-checkin-filters .chip.selected{background:#fff;color:#16181D}
  .pm-ck-row{display:grid;grid-template-columns:auto 1fr;gap:8px;margin:10px 0}
  .pm-ck-row .form-input{margin:0!important;border-radius:12px;min-height:46px}
  #prem-walkin-trigger.pm-walk{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;min-height:46px;border-radius:12px;border:1px dashed var(--border-strong);background:var(--bg-card);color:var(--text);font-weight:800;font-size:14px;font-family:inherit;margin:0 0 12px;cursor:pointer;box-shadow:none}
  #prem-checkin-list .prem-loc-group{border:1px solid var(--border);border-radius:16px;overflow:hidden;margin-bottom:10px;box-shadow:none;background:var(--bg-card)}
  #prem-checkin-list .prem-loc-head{background:var(--pm-cream);padding:12px 14px;font-weight:800;font-size:16px;display:flex;align-items:center;gap:10px}
  #prem-checkin-list .prem-loc-head > span:first-child{flex:1}
  #prem-checkin-list .prem-loc-count{background:rgba(107,78,22,.12);color:var(--pm-br);border:0;border-radius:999px;padding:2px 10px;font-weight:800;font-size:13px}
  #prem-checkin-list .prem-loc-count.done{background:#E8F5EC;color:#166534}
  #prem-checkin-list .prem-loc-body > div[style*="letter-spacing:1px"]{color:var(--pm-br)!important}
  #prem-checkin-list .prem-row{padding:10px 0;border-top:1px solid var(--border);gap:8px}
  #prem-checkin-list .prem-row-name{font-size:16px;font-weight:800}
  #prem-checkin-list .prem-row-meta{font-size:13px;color:var(--text-2)}
  #prem-checkin-list .prem-status-btn,#prem-checkin-list .prem-move-btn{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);font-size:18px;font-weight:800;box-shadow:none}
  #prem-checkin-list .prem-status-btn.p{color:var(--pm-ok)}
  #prem-checkin-list .prem-status-btn.a{color:var(--pm-bad)}
  #prem-checkin-list .prem-status-btn.p.on{background:var(--pm-ok);border-color:var(--pm-ok);color:#fff}
  #prem-checkin-list .prem-status-btn.a.on{background:var(--pm-bad);border-color:var(--pm-bad);color:#fff}
  #prem-manager-tools{border:1px solid var(--border);border-radius:16px;background:var(--bg-card);box-shadow:none}
  #prem-roster-card.pm-plain{background:none;border:0;box-shadow:none;padding:0!important}
  #prem-roster-card.pm-plain #prem-roster-title,#prem-roster-card.pm-plain #prem-roster-sub{display:none}
  .pm-loc{background:var(--bg-card);border:1px solid var(--border);border-radius:18px;padding:16px;margin-bottom:12px}
  .pm-loc small{font-size:13px;font-weight:700;color:var(--text-2)}
  .pm-loc b{display:block;font-size:26px;font-weight:800;line-height:1.15;margin:6px 0 4px}
  .pm-loc span{font-size:14px;color:var(--text-2)}
  .pm-team{background:var(--bg-card);border:1px solid var(--border);border-radius:18px;padding:14px 16px;margin-bottom:12px}
  .pm-team h3{font-size:16px;font-weight:800;margin:0 0 4px}
  .pm-mate{display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--border)}
  .pm-av{width:38px;height:38px;min-width:38px;border-radius:50%;background:var(--pm-cream);color:var(--pm-br);display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:800}
  .pm-mate b{display:block;font-size:15px;font-weight:800}
  .pm-mate small{font-size:13px;color:var(--text-2)}
  /* Bottle Tracker (overlay) — higher specificity than its own built-in style block */
  html body #bt-overlay .bt-wrap .bt-head{position:sticky;top:0;z-index:6;margin:0 -14px 12px;padding:calc(env(safe-area-inset-top) + 12px) 14px 12px;background:var(--bg-card);border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:flex-start;gap:12px}
  html body #bt-overlay .bt-wrap .bt-back{width:44px;height:44px;min-width:44px;border-radius:12px;padding:0;display:flex;align-items:center;justify-content:center;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text)}
  html body #bt-overlay .bt-wrap .bt-sub{font-size:13px;font-weight:700;color:var(--pm-br);margin:0}
  html body #bt-overlay .bt-wrap .bt-title{font-size:20px;font-weight:800;letter-spacing:0}
  html body #bt-overlay #bt-tabs{display:flex;gap:8px;overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 0 14px;padding:2px 0 4px;scrollbar-width:none}
  html body #bt-overlay #bt-tabs::-webkit-scrollbar{display:none}
  html body #bt-overlay #bt-tabs .chip{flex:0 0 auto;flex-direction:row;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-size:15px;font-weight:800;box-shadow:none}
  html body #bt-overlay #bt-tabs .chip .bt-ti{display:none}
  html body #bt-overlay #bt-tabs .chip.selected{background:var(--pm-br);border-color:var(--pm-br);color:#fff}
  [data-theme="dark"] body #bt-overlay #bt-tabs .chip.selected{color:#2A2218}
  html body #bt-overlay .bt-panel,html body #bt-overlay .card{border-radius:18px;box-shadow:none}
  html body #bt-overlay .notice.info{background:var(--bg-elevated);border:1px solid var(--border);color:var(--text-2)}
  html body #bt-overlay .btn-primary{background:#16181D;border-color:#16181D;color:#fff;box-shadow:none}
  [data-theme="dark"] body #bt-overlay .btn-primary{background:#fff;border-color:#fff;color:#16181D}
  html body #bt-overlay .bt-count{background:var(--pm-br)}
  html body #bt-overlay .bt-seg button.on{background:var(--pm-br);border-color:var(--pm-br)}
  html body #bt-overlay .bt-add>summary{color:var(--pm-br)}
  html body #bt-overlay .bt-scanrow{flex-wrap:wrap}
  html body #bt-overlay .bt-scanrow > .btn{flex:1 1 100%!important}
  html body #bt-overlay .bt-scanbtn{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:118px;border-radius:18px!important;background:#1E1A14!important;border:0!important;color:#fff!important;outline:2px dashed rgba(244,201,122,.7);outline-offset:-12px}
  html body #bt-overlay .bt-scanbtn .bt-scan-ic{color:var(--pm-gold);display:flex}
  html body #bt-overlay .bt-scanbtn b{font-size:17px;font-weight:800}
  html body #bt-overlay .bt-scanbtn small{font-size:12px;opacity:.8;font-weight:600}
  /* camera screens: keep the top text and Done clear of the clock / home bar */
  #bt-scan > div:first-child{padding-top:calc(10px + env(safe-area-inset-top))!important}
  #bt-scan > div:last-child{padding-bottom:calc(12px + env(safe-area-inset-bottom))!important}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# ---- Premium home markup ----
a = t.index('<div class="screen" id="screen-premium">'); b = t.index('<!-- ============ WAREHOUSE MANAGER — CREATE TRANSFER', a)
blk = t[a:b]
def br(old, new):
    global blk
    if blk.count(old) != 1: raise SystemExit('prem anchor ' + old[:70])
    blk = blk.replace(old, new)
br('''      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px">
        <div style="min-width:0">
          <div style="font-size:10px;font-weight:800;letter-spacing:1px;opacity:0.85">GAME DAY</div>
          <div style="font-size:15px;font-weight:800;margin-top:2px" id="prem-gameday-title">Game Day</div>
          <div style="font-size:12px;opacity:0.92;margin-top:3px;line-height:1.45" id="prem-gameday-lines"></div>
        </div>
        <div style="font-size:20px;opacity:0.8">›</div>
      </div>''', '''      <div class="pm-gd">
        <div class="pm-gd-ic">''' + I_CAL + '''</div>
        <div style="min-width:0">
          <div class="pm-gd-k">Game day · Premium</div>
          <div id="prem-gameday-title">Game Day</div>
          <div id="prem-gameday-lines"></div>
        </div>
        <div class="pm-gd-btn">Details</div>
      </div>''')
br('''    <button class="big-action" id="prem-bottles-btn" style="border-left:4px solid var(--asu-maroon);display:none;margin-bottom:12px" onclick="openLiquorBottles()">
      <span class="icon">🍾</span>
      <span class="text"><div>Bottle Tracker</div><div class="sub">Premium liquor · tag · scan empties · what's open where</div></span>
    </button>''', '''    <button class="pm-bt" id="prem-bottles-btn" style="display:none" onclick="openLiquorBottles()">
      <span class="pm-bt-ic">''' + I_BOTTLE + '''</span>
      <span style="min-width:0"><div class="pm-bt-t">Bottle Tracker</div><div class="pm-bt-s">Tag · move · sell · scan empties · what's open where</div><div class="pm-chips" id="pm-bt-chips"></div></span>
      <span class="pm-bt-chev">''' + I_CHEV + '''</span>
    </button>''')
br('''      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
        <div style="font-weight:800;font-size:15px">✅ Check-ins</div>
        <input class="form-input" type="date" id="prem-checkin-date" onchange="premiumRenderCheckins()" style="margin:0;width:auto;padding:8px 10px;font-size:13px">
      </div>
      <div id="prem-checkin-progress" class="prem-progress"><div id="prem-checkin-progress-bar" class="prem-progress-bar" style="width:0%"></div></div>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
        <div id="prem-checkin-summary" class="prem-progress-label">0 present · 0 total</div>
        <div style="display:flex;gap:6px">
          <button class="prem-export-btn" onclick="premiumExportCheckinsCSV()">⬇️ CSV</button>
          <button class="prem-export-btn" onclick="premiumExportCheckinsPDF()">🖨️ PDF</button>
        </div>
      </div>

      <input class="form-input" type="text" id="prem-checkin-search" placeholder="🔍 Find a person…" oninput="premiumRenderCheckinsList()" style="margin:10px 0 8px">
      <div class="chip-row" id="prem-checkin-filters" style="margin-bottom:10px">''', '''      <div class="pm-ck-h">
        <div><b>Check-ins</b><div id="prem-checkin-summary" class="prem-progress-label">0 present · 0 total</div></div>
        <div style="display:flex;gap:6px">
          <button class="prem-export-btn" onclick="premiumExportCheckinsCSV()">CSV</button>
          <button class="prem-export-btn" onclick="premiumExportCheckinsPDF()">PDF</button>
        </div>
      </div>
      <div id="prem-checkin-progress" class="prem-progress"><div id="prem-checkin-progress-bar" class="prem-progress-bar" style="width:0%"></div><div id="pm-prog-abs"></div></div>
      <div class="chip-row" id="prem-checkin-filters" style="margin-bottom:0">''')
br('''        <button class="chip" data-f="absent" onclick="premiumSetCheckinFilter('absent',this)">Absent</button>
      </div>''', '''        <button class="chip" data-f="absent" onclick="premiumSetCheckinFilter('absent',this)">Absent</button>
      </div>
      <div class="pm-ck-row">
        <input class="form-input" type="date" id="prem-checkin-date" onchange="premiumRenderCheckins()">
        <input class="form-input" type="text" id="prem-checkin-search" placeholder="Find a person…" oninput="premiumRenderCheckinsList()">
      </div>''')
br('''      <button class="sub-menu-btn smb-green" id="prem-walkin-trigger" onclick="premiumOpenWalkin()">
        <span class="smb-icon">➕</span>
        <div><div class="smb-label">Add Walk-in Worker</div><div class="smb-sub">Someone here but not on today's schedule</div></div>
      </button>''', '''      <button class="pm-walk" id="prem-walkin-trigger" onclick="premiumOpenWalkin()">''' + I_PLUS + '''<span>Add walk-in worker</span></button>''')
br('<summary><span>🧰 Premium tools</span>', '<summary><span>Premium tools</span>')
br('<div style="font-weight:700;font-size:14px;margin-bottom:4px">⭐ Premium locations</div>', '<div style="font-weight:800;font-size:15px;margin-bottom:4px">Premium locations</div>')
t = t[:a] + blk + t[b:]

# header + bottle chips + counts on filter chips
rep("  if (headerLabel) headerLabel.textContent = label;\n  const nameEl = document.getElementById('prem-name');",
    "  if (headerLabel) headerLabel.textContent = label;\n  pmHeaderSync(role);\n  const nameEl = document.getElementById('prem-name');")
rep("""  if (isMgr) {
    await premiumLoadLocations();
    await premiumRenderCheckins();
  }""", """  if (isMgr) {
    pmBottleChips();
    await premiumLoadLocations();
    await premiumRenderCheckins();
  }""")
rep("  if (!total) { list.innerHTML = ''; return; }\n\n  const q = (document.getElementById('prem-checkin-search')",
    "  pmCheckinCounts();\n  if (!total) { list.innerHTML = ''; return; }\n\n  const q = (document.getElementById('prem-checkin-search')")
rep("lines.push('🕓 ' + [g.gates_open && ('Gates ' + g.gates_open), g.start_time && ('Kickoff ' + g.start_time)].filter(Boolean).join(' · '));\n  if (g.show_meals && g.meals_text) lines.push('🍽️ ' + String(g.meals_text).split('\\n')[0]);\n  if (g.show_policy && g.policy_text) lines.push('😊 ' + String(g.policy_text).split('\\n')[0]);\n  document.getElementById('prem-gameday-lines')",
    "lines.push([g.gates_open && ('Gates ' + g.gates_open), g.start_time && ('Kickoff ' + g.start_time)].filter(Boolean).join(' · '));\n  if (g.show_meals && g.meals_text) lines.push(String(g.meals_text).split('\\n')[0]);\n  if (g.show_policy && g.policy_text) lines.push(String(g.policy_text).split('\\n')[0]);\n  document.getElementById('prem-gameday-lines')")

# employee roster: "Your location today" + "Also covering"
rep("""  if (!rows.length) { el.innerHTML = '<div style="font-size:11px;color:var(--text-3)">Nothing to show yet.</div>'; return; }
  el.innerHTML = rows.map(r =>
    '<div style="padding:8px 0;border-bottom:1px solid var(--border)"><b>' + escapeHtml(r.name || r.employee_id) + '</b> <span style="color:var(--text-2)">· ' + escapeHtml(premiumRoleLabel(r.role)) + '</span><br><span style="color:var(--text-2)">' + escapeHtml((r.locations || []).join(', ') || '(no location)') + '</span></div>'
  ).join('');""", """  if (card) card.classList.add('pm-plain');
  const locCard = '<div class="pm-loc"><small>Your location' + (myLocations.length === 1 ? '' : 's') + ' today</small><b>' + escapeHtml(myLocations.length ? myLocations.join(', ') : 'Not assigned yet') + '</b><span>' + escapeHtml(myLocations.length ? premiumRoleLabel(state.staffAccount && state.staffAccount.role) : 'Ask your Premium Manager to assign you.') + '</span></div>';
  const mates = rows.filter(r => String(r.employee_id) !== String(myId));
  if (!mates.length) { el.innerHTML = locCard; return; }
  el.innerHTML = locCard + '<div class="pm-team"><h3>Also covering ' + escapeHtml(myLocations.join(', ')) + '</h3>' + mates.map(r => {
    const nm = whDisp(r.name || r.employee_id), ini = nm.split(/\\s+/).filter(Boolean).map(w => w[0]).slice(0, 2).join('').toUpperCase();
    return '<div class="pm-mate"><span class="pm-av">' + escapeHtml(ini) + '</span><div><b>' + escapeHtml(nm) + '</b><small>' + escapeHtml(premiumRoleLabel(r.role)) + '</small></div></div>';
  }).join('') + '</div>';""")

# ---- Bottle Tracker ----
rep("""    '<div class="bt-head"><div><div class="bt-title">🍾 Bottle Tracker</div><div class="bt-sub">' + escapeHtml([who, btIsSeller() ? 'Suite bottle sales' : 'Premium liquor'].filter(Boolean).join(' · ')) + '</div></div><button class="bt-close" onclick="closeLiquorBottles()">Close</button></div>' +""",
    """    '<div class="bt-head"><button class="bt-close bt-back" onclick="closeLiquorBottles()" aria-label="Close Bottle Tracker">""" + I_BACK.replace("'", "\\'") + """</button><div style="min-width:0"><div class="bt-sub">' + escapeHtml(['Premium', whDisp(who)].filter(Boolean).join(' · ')) + '</div><div class="bt-title">Bottle Tracker</div></div></div>' +""")
rep("""  return '<div style="display:flex;gap:6px;margin:6px 0 10px"><button class="btn btn-primary" style="margin:0;flex:3;font-size:16px;padding:14px" onclick="btScan(\\'' + action + '\\')">📷 Scan barcode</button>' +""",
    """  return '<div class="bt-scanrow" style="display:flex;gap:6px;margin:6px 0 10px"><button class="btn btn-primary bt-scanbtn" style="margin:0" onclick="btScan(\\'' + action + '\\')"><span class="bt-scan-ic">""" + I_SCAN.replace("'", "\\'") + """</span><b>Tap to scan the barcode</b><small>Beeps on each scan · keeps the camera open</small></button>' +""")

rep(">🔢 Read number<br>", ">Read number<br>")
JS = r'''
// fix-189: Premium header ("Premium / Hi <first>"), bottle chips, check-in chip counts. Display only.
function pmHeaderSync(role) {
  const scr = document.getElementById('screen-premium'); if (!scr) return;
  let h = document.getElementById('pm-top');
  if (!h) {
    h = document.createElement('div'); h.id = 'pm-top';
    h.innerHTML = '<div style="min-width:0"><div class="pm-k" id="pm-kicker">Premium</div><div class="pm-t" id="pm-hi">Hi</div></div>' +
      '<div class="pm-r"><button class="pm-ib" onclick="toggleTheme()" aria-label="Toggle light/dark theme">__MOON__</button><button class="pm-ib" onclick="staffLogout()" aria-label="Sign out">__OUT__</button></div>';
    scr.insertBefore(h, scr.firstChild);
  }
  const nm = String((state.staffAccount && state.staffAccount.name) || '');
  const first = nm.includes(',') ? nm.split(',')[1].trim().split(' ')[0] : nm.split(' ')[0];
  document.getElementById('pm-hi').textContent = 'Hi ' + (first || 'there');
  document.getElementById('pm-kicker').textContent = role === 'premium_manager' ? 'Premium manager' : 'Premium';
}
async function pmBottleChips() {
  const el = document.getElementById('pm-bt-chips'); if (!el) return;
  try {
    const since = new Date(stadiumDay() + 'T06:00:00').toISOString();
    const [open, sold] = await Promise.all([
      sb('liquor_bottles?status=eq.open&select=id'),
      sb('liquor_bottles?status=eq.sold&sold_at=gte.' + encodeURIComponent(since) + '&select=id')]);
    const chips = [];
    if (Array.isArray(open)) chips.push('<span class="pm-chip">' + open.length + ' open</span>');
    if (Array.isArray(sold)) chips.push('<span class="pm-chip ok">' + sold.length + ' sold today</span>');
    el.innerHTML = chips.join('');
  } catch (e) { el.innerHTML = ''; }
}
function pmCheckinCounts() {
  const rows = (typeof _premScheduleRows !== 'undefined' && Array.isArray(_premScheduleRows)) ? _premScheduleRows : [];
  const n = { all: rows.length, present: rows.filter(r => r.status === 'present').length, absent: rows.filter(r => r.status === 'absent').length };
  n.missing = n.all - n.present - n.absent;
  const L = { all: 'All', missing: 'Not checked in', present: 'Present', absent: 'Absent' };
  document.querySelectorAll('#prem-checkin-filters .chip[data-f]').forEach(c => { const f = c.dataset.f; if (L[f]) c.textContent = L[f] + ' ' + n[f]; });
  const ab = document.getElementById('pm-prog-abs'); if (ab) ab.style.width = (n.all ? Math.round(n.absent / n.all * 100) : 0) + '%';
  const s = document.getElementById('prem-checkin-summary'); if (s && n.all) s.textContent = n.present + ' present · ' + n.all + ' on the list';
}
'''.replace('__MOON__', I_MOON.replace("'", "\\'")).replace('__OUT__', I_OUT.replace("'", "\\'"))
k = t.index('function premiumRoleLabel(role) {'); t = t[:k] + JS.lstrip('\n') + t[k:]

t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-04-fix-189'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
