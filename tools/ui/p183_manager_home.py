"""fix-183: Manager / Support Manager / Admin home = approved mockup (Manager.dc.html, phone; centered on laptop).
Same buttons, ids and functions. New header (aramark · Manager / Support manager / Admin, date,
dark-mode, alerts, sign out), game-day card with Details, Game-Day Feedback row, the 4 tiles with
line icons and an open-requests chip, all-stand rows and Manager Tools items with line icons.
Premium sellers: Sell only (Look up removed; they never had the CSV)."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=22: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
IC = {
 'checks': SV('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v2h6V3M9 11l2 2 4-4M9 17h6"/>', 24),
 'req': SV('<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>', 24),
 'food': SV('<path d="M10 14V5a2 2 0 1 1 4 0v9"/><circle cx="12" cy="17.5" r="3.5"/><path d="M12 14v3.5"/>', 24),
 'team': SV('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M16.5 14.6c2.6.3 4.4 2.1 5 5.4"/>', 24),
 'live': SV('<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>'),
 'status': SV('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>'),
 'box': SV('<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'),
 'qr': SV('<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v7h-4M14 21v-3"/>'),
 'bell': SV('<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9M10 21h4"/>', 20),
 'moon': SV('<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>', 20),
 'out': SV('<path d="M15 4h4v16h-4M10 17l-5-5 5-5M5 12h11"/>', 20),
 'tools': SV('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>'),
 'cal': SV('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
 'chat': SV('<path d="M4 5h16v11H9l-5 4z"/>'),
 'arrow': SV('<path d="M7 17L17 7M9 7h8v8"/>', 18),
 'chev': SV('<path d="M6 9l6 6 6-6"/>', 20),
 # Manager Tools items
 'admin': SV('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1A1.7 1.7 0 0 0 9 19.4a1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1A1.7 1.7 0 0 0 4.6 9a1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>'),
 'inv': SV('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v2h6V3M9 10h6M9 14h6M9 18h3"/>'),
 'maint': SV('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-.5-.5-2.5z"/>'),
 'refunds': SV('<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M7 10v4M17 10v4"/>'),
 'reports': SV('<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>'),
 'runners': SV('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'),
 'times': SV('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'transfers': SV('<path d="M4 8h13l-3-3M20 16H7l3 3"/>'),
 'rsaccess': SV('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
 'bottles': SV('<path d="M10 2h4v4l1.5 3v12a1 1 0 0 1-1 1h-5a1 1 0 0 1-1-1V9L10 6z"/>'),
}
SCOPE = '#mgr-simple-shell'
CSS = '''
  /* fix-183: Manager / Support / Admin home = mockup */
  #screen-bedcheck:has(#mgr-simple-shell:not([style*="none"])) .brand-header{display:none}
  #mg-top{display:none;align-items:center;justify-content:space-between;gap:12px;padding:calc(env(safe-area-inset-top) + 14px) 16px 14px;background:var(--bg-card);border-bottom:1px solid var(--border);position:sticky;top:0;z-index:40}
  #screen-bedcheck:has(#mgr-simple-shell:not([style*="none"])) #mg-top{display:flex}
  #mg-top .mg-brand{font-size:18px;font-weight:800;color:var(--text);white-space:nowrap}
  #mg-top .mg-brand b{color:#C8102E}#mg-top .mg-brand span{font-size:14px;font-weight:700;color:#C8102E}
  #mg-top .mg-sub{display:block;font-size:12px;font-weight:600;color:var(--text-2);margin-top:2px}
  #mg-top .mg-acts{display:flex;gap:8px}
  #mg-top .mg-ib{width:44px;height:44px;border:1px solid var(--border);background:var(--bg-card);color:var(--text);border-radius:12px;display:flex;align-items:center;justify-content:center;cursor:pointer}
  body:has(#screen-bedcheck.active #mgr-simple-shell:not([style*="none"])) #conn-indicator{top:auto!important;bottom:calc(env(safe-area-inset-bottom) + 14px)!important;left:12px!important;right:auto!important}
  #screen-bedcheck:has(#mgr-simple-shell:not([style*="none"])) .content{max-width:760px;margin:0 auto;width:100%;padding:14px 16px 90px;box-sizing:border-box}
  S .gameday-banner{background:#7A0F22;border:0;border-radius:18px;padding:14px 16px;color:#fff}
  S .gameday-banner > div{gap:12px}
  S .mg-gd-ic{width:44px;height:44px;min-width:44px;border-radius:12px;background:rgba(255,255,255,.15);display:flex;align-items:center;justify-content:center}
  S .mg-gd-det{background:#FFC72C;color:#16181D;border-radius:12px;font-size:15px;font-weight:800;padding:12px 14px;white-space:nowrap}
  S .stand-card{border-radius:16px;padding:16px;box-shadow:none}
  S .stand-card::before{display:none}
  S .stand-card .full-name{font-size:20px;font-weight:800;margin-bottom:8px}
  S .role-badge{font-size:12px;font-weight:800;text-transform:none;letter-spacing:0;border-radius:999px;padding:5px 10px;background:#FDECEE;color:#8E0E22}
  [data-theme="dark"] S .role-badge{background:rgba(200,16,46,.2);color:#FFB3BE}
  S .working-stand-control{border-radius:12px;margin-top:12px}
  S .working-stand-control .ws-label{text-transform:none;letter-spacing:0;font-size:13px;font-weight:700}
  S .working-stand-control select{min-height:48px;font-size:16px;font-weight:700;border-radius:12px}
  S #mgr-simple-feedback-btn{display:flex;align-items:center;gap:12px;width:100%;text-align:left;background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:12px 14px;min-height:64px;color:var(--text);margin:12px 0}
  S .mg-fb-ic{width:44px;height:44px;min-width:44px;border-radius:12px;background:#F1E8FB;color:#5B2B8C;display:flex;align-items:center;justify-content:center}
  [data-theme="dark"] S .mg-fb-ic{background:rgba(147,51,234,.2);color:#D8B4FE}
  S #mgr-simple-feedback-btn b{display:block;font-size:16px;font-weight:800}
  S #mgr-simple-feedback-btn small{font-size:13px;color:var(--text-2)}
  S #mgr-simple-feedback-btn .mg-arrow{margin-left:auto;color:var(--text-2)}
  S .action-tiles{gap:10px}
  S .action-tile{display:flex;flex-direction:column;align-items:flex-start;gap:8px;padding:14px;min-height:150px;text-align:left;border-radius:16px;box-shadow:none;background:var(--bg-card)!important;border:1px solid var(--border)!important;color:var(--text)!important;position:relative}
  S .action-tile .tile-label{font-size:17px;font-weight:800;color:var(--text)!important}
  S .action-tile .tile-sub{font-size:13px;line-height:1.35;color:var(--text-2)!important;margin:0}
  S .action-tile .tile-icon{width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:0;margin:0}
  S .mg-ic-checks{background:#E8F5EC;color:#166534}S .mg-ic-req{background:#FDECEE;color:#C8102E}
  S .mg-ic-food{background:#FDF1E3;color:#8A4205}S .mg-ic-team{background:#E6EDFB;color:#163E91}
  [data-theme="dark"] S .mg-ic-checks{background:rgba(22,163,74,.18);color:#7EE2A0}[data-theme="dark"] S .mg-ic-req{background:rgba(200,16,46,.2);color:#FF8A9C}
  [data-theme="dark"] S .mg-ic-food{background:rgba(217,119,6,.18);color:#F7C58A}[data-theme="dark"] S .mg-ic-team{background:rgba(59,130,246,.18);color:#9DB8FF}
  S .tile-badge{position:static!important;align-self:flex-start;background:#FDECEE!important;color:#9B0C24!important;border-radius:999px;padding:4px 10px;font-size:12px;font-weight:800;margin-top:auto}
  S .tile-badge::after{content:' open'}
  S .section-title{font-size:13px;font-weight:800;color:var(--text-2);letter-spacing:.02em;text-transform:none;margin:18px 2px 8px}
  S .big-action{display:flex;align-items:center;gap:12px;border-radius:16px;border:1px solid var(--border)!important;border-left:1px solid var(--border)!important;min-height:68px;padding:12px 14px;background:var(--bg-card);box-shadow:none;width:100%;margin:0 0 10px}
  S .big-action .icon{width:40px;height:40px;min-width:40px;border-radius:12px;background:#E6EDFB;color:#163E91;display:flex;align-items:center;justify-content:center;font-size:0}
  [data-theme="dark"] S .big-action .icon{background:rgba(59,130,246,.18);color:#9DB8FF}
  S .big-action .text>div:first-child{font-size:16px;font-weight:800}
  S .big-action .text .sub{font-size:13px;color:var(--text-2)}
  S #mgr-tools-toggle .icon{background:#FFF4D6;color:#8A5A00}
  [data-theme="dark"] S #mgr-tools-toggle .icon{background:rgba(245,158,11,.18);color:#F7C58A}
  S #mgr-tools-chevron{font-size:0!important;display:flex;color:var(--text-2)}
  S .mgr-tools-grid .big-action .icon{background:var(--bg-elevated);color:var(--text)}
  @media(min-width:900px){S #mgr-simple-lead-actions .action-tiles{grid-template-columns:repeat(4,1fr)} S #mgr-simple-supervisor-actions{display:grid;grid-template-columns:1fr 1fr;column-gap:10px} S #mgr-simple-supervisor-actions .section-title{grid-column:1/-1}}
'''.replace('S ', SCOPE + ' ')
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

a = t.index('<div id="mgr-simple-shell">'); b = t.index('<!-- V11.4 SUPPORT MANAGER', a)
blk = t[a:b]
def brep(old, new, cnt=1):
    global blk
    n = blk.count(old)
    if n != cnt: raise SystemExit(f'mgr anchor count {n}: {old[:80]!r}')
    blk = blk.replace(old, new)
brep('''        <div style="display:flex;justify-content:space-between;align-items:center">
          <div>''', '''        <div style="display:flex;justify-content:space-between;align-items:center">
          <span class="mg-gd-ic">''' + IC['cal'] + '''</span><div style="flex:1;min-width:0">''')
brep('''          <div style="font-size:20px;opacity:0.8">›</div>''', '''          <span class="mg-gd-det">Details</span>''')
brep('''        <span>🗣️ Game-Day Feedback</span>
        <span class="sub">Compliment, concern, or issue ↗</span>''', '''        <span class="mg-fb-ic">''' + IC['chat'] + '''</span><span><b>Game-Day Feedback</b><small>Compliment, concern, or issue</small></span><span class="mg-arrow">''' + IC['arrow'] + '''</span>''')
for oc, emo, key in [('mgrSimpleChecks()', '📋', 'checks'), ('mgrSimpleRequests()', '📦', 'req'), ('mgrSimpleFoodSafety()', '🌡️', 'food'), ('mgrSimpleTeam()', '👥', 'team')]:
    m = re.search(r'onclick="' + re.escape(oc) + r'">\s*<span class="tile-icon">' + re.escape(emo) + '</span>', blk)
    if not m: raise SystemExit('tile ' + oc)
    blk = blk[:m.start()] + m.group(0).replace('<span class="tile-icon">' + emo + '</span>', '<span class="tile-icon mg-ic-' + key + '">' + IC[key] + '</span>') + blk[m.end():]
brep('<div class="action-tile tile-red" onclick="mgrSimpleRequests()">', '<div class="action-tile" onclick="mgrSimpleRequests()">')
for oc, emo, key in [('goInvTracker()', '📦', 'box'), ('showScLogins()', '🏪', 'qr'), ('goAllStandsLive()', '📊', 'live'), ('goAllChecksStatus()', '📋', 'status'), ('goAlertsCheck()', '📲', 'bell'), ('toggleManagerToolsMenu()', '🧰', 'tools')]:
    m = re.search(r'onclick="' + re.escape(oc) + r'">\s*<span class="icon">' + re.escape(emo) + '</span>', blk)
    if not m: raise SystemExit('row ' + oc)
    blk = blk[:m.start()] + m.group(0).replace('<span class="icon">' + emo + '</span>', '<span class="icon">' + IC[key] + '</span>') + blk[m.end():]
brep('<span id="mgr-tools-chevron" style="margin-left:auto;font-size:18px;color:var(--text-3);transition:transform .2s">▾</span>',
     '<span id="mgr-tools-chevron" style="margin-left:auto;font-size:18px;color:var(--text-3);transition:transform .2s">' + IC['chev'] + '</span>')
t = t[:a] + blk + t[b:]
rep("  if(chev)chev.textContent='▾';", "  if(chev)chev.innerHTML='" + IC['chev'] + "';")
rep('<span class="icon">${it.icon}</span>', '<span class="icon">${MG_TOOL_IC[it.key]||it.icon}</span>')
# header
rep('''<div class="screen" id="screen-bedcheck">
  <div class="brand-header">''', '''<div class="screen" id="screen-bedcheck">
  <div id="mg-top"><span><span class="mg-brand">aramark <b>·</b> <span id="mg-role">Manager</span></span><span class="mg-sub" id="mg-date"></span></span>
    <div class="mg-acts"><button class="mg-ib" onclick="toggleTheme()" aria-label="Toggle light/dark theme">''' + IC['moon'] + '''</button><button class="mg-ib" onclick="requestPushPermission()" aria-label="Turn on alerts">''' + IC['bell'] + '''</button><button class="mg-ib" onclick="staffLogout()" aria-label="Sign out">''' + IC['out'] + '''</button></div></div>
  <div class="brand-header">''')
import json
JS = '''
// ── fix-183: manager home header (mockup). Reads the same labels the old header shows. ──
const MG_TOOL_IC = ''' + json.dumps({k: IC[k] for k in ['admin', 'inv', 'maint', 'refunds', 'reports', 'runners', 'times', 'transfers', 'rsaccess', 'bottles']}) + ''';
function mgHeaderSync() {
  const r = document.getElementById('mgr-role-label'), d = document.getElementById('bc-meta'), mr = document.getElementById('mg-role'), md = document.getElementById('mg-date');
  if (mr && r) { const s = String(r.textContent || 'Manager').trim().toLowerCase(); mr.textContent = s.charAt(0).toUpperCase() + s.slice(1); }
  if (md && d) md.textContent = d.textContent || '';
}
(function () { const go = () => { mgHeaderSync(); ['mgr-role-label', 'bc-meta'].forEach(id => { const el = document.getElementById(id); if (el) new MutationObserver(mgHeaderSync).observe(el, {childList: true, characterData: true, subtree: true}); }); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
'''
rep("// Show/hide the Manager Tools menu.\nfunction toggleManagerToolsMenu(){", JS + "// Show/hide the Manager Tools menu.\nfunction toggleManagerToolsMenu(){")
# Premium sellers: Sell only
rep("const tabs = btIsSeller() ? ['sell:💵 Sell a bottle', 'look:🔎 Look up'] :", "const tabs = btIsSeller() ? ['sell:💵 Sell a bottle'] :")
rep("btTab(btIsSeller() ? (tab === 'look' ? 'look' : 'sell') : (tab || _bt.tab || 'tag'));", "btTab(btIsSeller() ? 'sell' : (tab || _bt.tab || 'tag'));")
rep("  if (btIsSeller() && t !== 'sell' && t !== 'look') t = 'sell';", "  if (btIsSeller() && t !== 'sell') t = 'sell'; // fix-183: sellers get Sell only")
rep("async function btExportCSV() {", "async function btExportCSV() {\n  if (btIsSeller()) return toast('Only managers can download the bottle list', 'error');")
t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-1\d\d'", "BUILD_TAG = '2026-11-29-fix-183'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
