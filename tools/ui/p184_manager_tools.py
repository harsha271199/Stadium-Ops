"""fix-184: Manager Tools screens = ManagerTools.dc.html look, trimmed.
- Every tool opens under one header: back square + "Manager Tools" + the tool name. The old
  "Manager · MANAGER · Game-day operations" line (wrong for Admin) and the coverage strip are
  hidden while a tool is open.
- Inventory: date · Today · Load, the stand list, then only **Yellow Dog copy-paste** and
  **Download CSV (sheet order)**. Printable view, warehouse counts and the stock ledger are no
  longer shown here (their functions stay in the app; warehouse has its own counts screen).
- Buttons in every tool: white outlined / dark primary, 14px corners; intro notes compact."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=22: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

CSS = r'''
  /* fix-184: Manager Tools look */
  #screen-bedcheck.mt-tool .mgr-v10-role-line,#screen-bedcheck.mt-tool #mgr-coverage-profile{display:none!important}
  #screen-bedcheck.mt-tool #mgr-v10-shell{max-width:760px;margin:0 auto}
  #screen-bedcheck .mgr-v10-tool-back{display:none;align-items:center;gap:12px;width:100%;background:none;border:0;padding:4px 0 14px;margin:0 0 6px;border-bottom:1px solid var(--border);text-align:left;cursor:pointer;color:var(--text);font-family:inherit;box-shadow:none}
  #screen-bedcheck .mgr-v10-tool-back .mt-bk{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);display:flex;align-items:center;justify-content:center}
  #screen-bedcheck .mgr-v10-tool-back small{display:block;font-size:13px;font-weight:700;color:#C8102E}
  [data-theme="dark"] #screen-bedcheck .mgr-v10-tool-back small{color:#FF8A9A}
  #screen-bedcheck .mgr-v10-tool-back b{display:block;font-size:22px;font-weight:800;line-height:1.15}
  #screen-bedcheck.mt-tool .content .btn{border-radius:14px;min-height:50px;font-size:15px;font-weight:800;box-shadow:none}
  #screen-bedcheck.mt-tool .content .btn-ghost{background:var(--bg-card);border:1px solid var(--border-strong);color:var(--text)}
  #screen-bedcheck.mt-tool .content .btn-primary{background:#16181D;border-color:#16181D;color:#fff}
  [data-theme="dark"] #screen-bedcheck.mt-tool .content .btn-primary{background:#fff;color:#16181D}
  #screen-bedcheck.mt-tool .content .notice.info{font-size:13px!important;border-radius:12px;background:var(--bg-elevated)!important;border-color:var(--border)!important;color:var(--text-2)!important}
  #screen-bedcheck.mt-tool .content .form-input{border-radius:12px;min-height:48px}
  #mgr-inv .mt-inv-row{display:grid;grid-template-columns:1fr auto auto;gap:8px;align-items:center}
  #mgr-inv .mt-inv-row .btn{margin:0;width:auto;padding:0 16px;white-space:nowrap}
  #mgr-inv .mt-inv-acts{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
  #mgr-inv .mt-inv-acts .btn{margin:0;line-height:1.2}
  #mgr-inv .mt-inv-hidden{display:none}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

a = t.index('    <!-- Inventory tab -->'); b = t.index('    <!-- Transfers tab -->', a)
old = t[a:b]
for must in ['onclick="exportInvCSV()"', 'onclick="ydPasteOpen()"', 'id="mgr-inv-date"', 'id="mgr-inv-list"', 'id="mgr-whcounts-list"', 'id="mgr-ledger-list"']:
    if must not in old: raise SystemExit('inv block missing ' + must)
t = t[:a] + '''    <!-- Inventory tab (fix-184: only what managers use — Yellow Dog copy-paste + CSV) -->
    <div id="mgr-inv" style="display:none">
      <div class="mt-inv-row">
        <input class="form-input" type="date" id="mgr-inv-date" style="margin:0" aria-label="Game date">
        <button class="btn btn-ghost" onclick="document.getElementById('mgr-inv-date').value=localISODate();loadMgrInventory()">Today</button>
        <button class="btn btn-primary" onclick="loadMgrInventory()">Load</button>
      </div>
      <div id="mgr-inv-list" style="margin-top:12px"></div>
      <div class="mt-inv-acts">
        <button class="btn btn-primary" onclick="ydPasteOpen()" style="grid-column:1/-1">Yellow Dog copy-paste (sheet order)</button>
        <button class="btn btn-ghost" onclick="exportInvCSV()" style="grid-column:1/-1">Download CSV (sheet order)</button>
      </div>
      <div class="mt-inv-hidden"><div id="mgr-whcounts-list"></div><div id="mgr-ledger-list"></div></div>
    </div>

''' + t[b:]

rep('<button class="mgr-v10-tool-back" id="mgr-v10-tool-back" onclick="mgrSimpleToolBack()">← Back to Game-Day Home</button>',
    '<button class="mgr-v10-tool-back" id="mgr-v10-tool-back" onclick="mgrSimpleToolBack()" aria-label="Back to home"><span class="mt-bk">' + SV('<path d="M15 18l-6-6 6-6"/>') + '</span><span><small>Manager Tools</small><b id="mt-title">Tools</b></span></button>')
rep("""  const panel=document.getElementById('mgr-'+tab);if(panel)panel.style.display='block';
""", """  const panel=document.getElementById('mgr-'+tab);if(panel)panel.style.display='block';
  if(screen)screen.classList.add('mt-tool');
  { const ti=document.getElementById('mt-title'); if(ti)ti.textContent=({inv:'Inventory',reports:'Feedback & Records',times:'Break Time Sheets',transfers:'Transfers',refunds:'Refunds',maint:'Maintenance',runners:'Runner coverage',admin:'Admin Control',carts:'Golf cart log'})[tab]||'Tools'; }
""")
rep("""function mgrSimpleToolBack(){
  const screen=document.getElementById('screen-bedcheck');
  if(screen)screen.classList.remove('simple-tool-open');""", """function mgrSimpleToolBack(){
  const screen=document.getElementById('screen-bedcheck');
  if(screen)screen.classList.remove('simple-tool-open','mt-tool');""")
rep("""  state.standTaskReturnScreen='screen-submenu-requests';
  showScreen('screen-bedcheck');
  const screen=document.getElementById('screen-bedcheck');if(screen)screen.classList.add('simple-tool-open');""",
    """  state.standTaskReturnScreen='screen-submenu-requests';
  showScreen('screen-bedcheck');
  const screen=document.getElementById('screen-bedcheck');if(screen){screen.classList.add('simple-tool-open');screen.classList.remove('mt-tool');}""")
t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-1\d\d'", "BUILD_TAG = '2026-11-29-fix-184'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
