"""fix-179: Count In / Transfer / Count Out screen = approved mockup (Count.dc.html). LOOK ONLY.
Counting, saving, draft, submit and the Yellow Dog order are unchanged (same inputs, ids,
functions). Green header with the phase as title, an "x / y" pill, the three phases as tabs,
one bar per section; search with an "Only blank" button; bigger count boxes that turn green;
a floating "Next blank" button; a bottom bar that says the count is saved on this phone."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=20: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

CSS = r'''
  /* fix-179: Count screen (mockup) */
  #screen-inventory .page-header{background:#17663A;color:#fff;border:0;flex-wrap:wrap;padding:12px 16px 12px;gap:10px 12px;align-items:center;position:sticky;top:0;z-index:20}
  #screen-inventory .page-header .back-btn{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);color:#fff;font-size:0;padding:0;display:flex;align-items:center;justify-content:center}
  #screen-inventory .page-header .back-btn::after{content:none;display:none}
  #screen-inventory .page-header .back-btn svg{width:22px;height:22px}
  #screen-inventory .page-header > .iv-titles{flex:1;min-width:0;display:flex;flex-direction:column-reverse}
  #screen-inventory .page-title{color:#fff;font-size:22px;font-weight:800;line-height:1.15}
  #screen-inventory .page-sub{color:#D6F0DF;font-size:13px;font-weight:700;margin:0 0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  #screen-inventory .iv-pill{font-size:15px;font-weight:800;background:rgba(255,255,255,.18);color:#fff;border-radius:99px;padding:6px 12px;white-space:nowrap}
  #screen-inventory .iv-pill:empty{display:none}
  #screen-inventory #inv-phase-row{flex-basis:100%;display:grid;grid-template-columns:repeat(3,1fr);gap:4px;background:rgba(0,0,0,.22);border-radius:14px;padding:4px;margin:0;flex-wrap:nowrap}
  #screen-inventory #inv-phase-row .chip{margin:0;min-height:44px;border:0;border-radius:11px;background:transparent;color:#fff;font-size:15px;font-weight:800;padding:6px 4px;box-shadow:none;line-height:1.1;display:flex;align-items:center;justify-content:center}
  #screen-inventory #inv-phase-row .chip small,#screen-inventory #inv-phase-row .chip br,#screen-inventory #inv-phase-row .chip > div{display:none}
  #screen-inventory #inv-phase-row .chip.selected{background:#fff;color:#17663A}
  #screen-inventory .iv-segs{flex-basis:100%;display:flex;gap:4px}
  #screen-inventory .iv-segs:empty{display:none}
  #screen-inventory .iv-segs i{flex:1;height:6px;border-radius:99px;background:rgba(255,255,255,.25);overflow:hidden;display:block}
  #screen-inventory .iv-segs i b{display:block;height:100%;background:#fff;border-radius:99px}
  #screen-inventory .content{padding:12px 16px;max-width:720px;margin:0 auto;width:100%;box-sizing:border-box}
  #screen-inventory #inv-stand-picker select{width:100%;min-height:48px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-size:16px;font-weight:700;padding:0 12px;margin-bottom:10px}
  #screen-inventory #inv-progress{display:none!important}
  #screen-inventory #inv-info{font-size:13px!important;border-radius:12px}
  #screen-inventory .iv-search{display:flex;gap:8px;align-items:center;margin-bottom:10px;position:sticky;top:var(--iv-top,150px);z-index:6;background:var(--bg);padding:6px 0}
  #screen-inventory .iv-search .iv-s{flex:1;position:relative;min-width:0}
  #screen-inventory .iv-search .iv-s svg{position:absolute;left:12px;top:50%;transform:translateY(-50%);color:var(--text-2);pointer-events:none}
  #screen-inventory #inv-search{margin:0!important;min-height:48px;border-radius:12px;padding-left:40px!important;font-size:16px}
  #screen-inventory #inv-blank-btn{min-height:48px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-size:14px;font-weight:800;padding:0 12px;white-space:nowrap;font-family:inherit;cursor:pointer}
  #screen-inventory #inv-blank-btn.on{background:#17663A;border-color:#17663A;color:#fff}
  #screen-inventory #inv-blank-btn[hidden]{display:none}
  #screen-inventory .inv-cat-header{position:sticky!important;top:calc(var(--iv-top,150px) + 60px)!important;background:var(--bg-card)!important;border:1px solid var(--border)!important;border-left:1px solid var(--border)!important;border-radius:14px!important;padding:12px 14px!important;margin:14px 0 8px!important;font-size:15px!important;font-weight:800!important;letter-spacing:0!important;text-transform:none}
  #screen-inventory .inv-cat-header .inv-sec-left{font-size:14px;color:#15803D!important;font-weight:800!important}
  #screen-inventory .inv-row{border-radius:14px!important;padding:12px 14px!important;margin-bottom:8px!important;box-shadow:none!important;background:var(--bg-card)}
  #screen-inventory .inv-row-main{gap:12px}
  #screen-inventory .inv-row-name{font-size:16px;font-weight:700;line-height:1.25}
  #screen-inventory .inv-row-no{font-size:13px;color:var(--text-3);margin-right:6px}
  #screen-inventory .inv-row-meta{font-size:13px;font-weight:700;color:#A15C07;margin-top:3px}
  [data-theme="dark"] #screen-inventory .inv-row-meta{color:#F7C58A}
  #screen-inventory .inv-row-in{width:88px}
  #screen-inventory .inv-num:not(.inv-num-sm){min-height:56px;border-radius:12px!important;border:2px solid var(--border-strong)!important;font-size:22px!important}
  #screen-inventory .inv-num:focus{border-color:#17663A!important;box-shadow:0 0 0 3px rgba(23,102,58,.18)!important;outline:none}
  #screen-inventory .inv-done .inv-num:not(.inv-num-sm){border-color:#16A34A!important;background:#F0FBF4}
  [data-theme="dark"] #screen-inventory .inv-done .inv-num:not(.inv-num-sm){background:rgba(22,163,74,.14)}
  #screen-inventory .inv-num-sm{border-radius:10px!important;min-height:44px}
  #screen-inventory .iv-bar{position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--bg-card);border-top:1px solid var(--border);padding:8px 16px calc(8px + env(safe-area-inset-bottom));box-shadow:0 -4px 16px rgba(0,0,0,.08)}
  #screen-inventory .iv-bar > *{max-width:688px;margin-left:auto!important;margin-right:auto!important}
  #screen-inventory .iv-saved{display:flex;align-items:center;justify-content:center;gap:6px;font-size:13px;font-weight:700;color:#15803D;margin-bottom:6px}
  [data-theme="dark"] #screen-inventory .iv-saved{color:#6EE7A0}
  #screen-inventory #inv-submit-btn{min-height:54px;border-radius:14px;font-size:17px;font-weight:800;background:#17663A;color:#fff;border:0}
  #screen-inventory #inv-submit-btn{box-shadow:none!important}
  body:has(#screen-inventory.active) #conn-indicator{top:auto!important;bottom:calc(env(safe-area-inset-bottom) + 136px)!important;left:12px!important;right:auto!important}
  #screen-inventory #inv-submit-btn.iv-left{background:var(--bg-elevated);color:var(--text-2)}
  #screen-inventory .iv-yd{font-size:12px;color:var(--text-2);text-align:center;margin-top:6px}
  #screen-inventory #inv-next-fab{position:fixed;right:16px;bottom:calc(132px + env(safe-area-inset-bottom));z-index:51;display:none;align-items:center;gap:6px;min-height:48px;padding:0 18px;border-radius:99px;border:0;background:#16181D;color:#fff;font-size:15px;font-weight:800;font-family:inherit;box-shadow:0 6px 18px rgba(0,0,0,.25);cursor:pointer}
  #screen-inventory #inv-next-fab.on{display:flex}
  [data-theme="dark"] #screen-inventory #inv-next-fab{background:#fff;color:#16181D}
  #screen-inventory .content > div[style*="height:76px"]{height:150px!important}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

a = t.index('<div class="screen" id="screen-inventory">'); b = t.index('<!-- ============ REPORT IT ISSUE', a)
blk = t[a:b]
def brep(old, new, cnt=1):
    global blk
    n = blk.count(old)
    if n != cnt: raise SystemExit(f'count anchor count {n}: {old[:80]!r}')
    blk = blk.replace(old, new)
PHASE_OLD = '''    <label class="form-label" style="margin-top:0">Which phase? *</label>
    <div class="chip-row" id="inv-phase-row">
      <button class="chip success" onclick="selectInvPhase(this,'Count In')">🟢 Count In<br><small>opening</small><div id="inv-status-countin" style="font-size:9px;font-weight:400"></div></button>
      <button class="chip" onclick="selectInvPhase(this,'Transfer')">🚚 Transfer<br><small>during</small><div id="inv-status-transfer" style="font-size:9px;font-weight:400"></div></button>
      <button class="chip" onclick="selectInvPhase(this,'Count Out')">🔴 Count Out<br><small>closing</small><div id="inv-status-countout" style="font-size:9px;font-weight:400"></div></button>
    </div>
'''
brep(PHASE_OLD, '')
PHASE_NEW = '''    <div class="chip-row" id="inv-phase-row">
      <button class="chip" onclick="selectInvPhase(this,'Count In')">Count In<br><small>opening</small><div id="inv-status-countin" style="font-size:9px;font-weight:400"></div></button>
      <button class="chip" onclick="selectInvPhase(this,'Transfer')">Transfer<br><small>during</small><div id="inv-status-transfer" style="font-size:9px;font-weight:400"></div></button>
      <button class="chip" onclick="selectInvPhase(this,'Count Out')">Count Out<br><small>closing</small><div id="inv-status-countout" style="font-size:9px;font-weight:400"></div></button>
    </div>
    <div class="iv-segs" id="inv-segs"></div>
'''
brep('''    <div class="back-btn" role="button" tabindex="0" aria-label="Back" onclick="exitInventory()">←</div>
    <div><div class="page-title">Inventory count</div><div class="page-sub" id="inv-sub">—</div></div>
  </div>''', '''    <div class="back-btn" role="button" tabindex="0" aria-label="Back" onclick="exitInventory()">''' + SV('<path d="M15 18l-6-6 6-6"/>') + '''</div>
    <div class="iv-titles"><div class="page-title" id="inv-title">Inventory count</div><div class="page-sub" id="inv-sub">—</div></div>
    <span class="iv-pill" id="inv-hdr-count"></span>
''' + PHASE_NEW + '''  </div>''')
brep('''    <input type="text" class="form-input" id="inv-search" placeholder="🔍 Search items…" style="margin-bottom:10px" oninput="filterInvItems(this.value)">''',
     '''    <div class="iv-search"><div class="iv-s">''' + SV('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>', 18) + '''<input type="text" class="form-input" id="inv-search" placeholder="Find: “coors 24”, “cl 24”, “gloves”" style="margin-bottom:10px" oninput="filterInvItems(this.value)"></div><button type="button" id="inv-blank-btn" hidden onclick="invToggleBlankOnly()">Only blank</button></div>''')
brep('''  <div style="position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--bg-elevated,#1a1d24);border-top:1px solid var(--border,#2a2f3a);padding:10px 16px calc(10px + env(safe-area-inset-bottom));box-shadow:0 -4px 16px rgba(0,0,0,0.25)">
    <button class="btn btn-primary" id="inv-submit-btn" onclick="submitInventory()" style="margin:0">Submit count →</button>
  </div>''', '''  <button type="button" id="inv-next-fab" onclick="invJumpNextBlank()">''' + SV('<path d="M12 5v14M6 13l6 6 6-6"/>', 18) + '''Next blank</button>
  <div class="iv-bar">
    <div class="iv-saved" id="inv-saved-note" style="display:none">''' + SV('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 16) + '''Saved on this phone as you type · safe to close</div>
    <button class="btn btn-primary" id="inv-submit-btn" onclick="submitInventory()" style="margin:0">Submit count →</button>
    <div class="iv-yd">The download / report is in Yellow Dog sheet order.</div>
  </div>''')
t = t[:a] + blk + t[b:]

# section headers: same text, no inline colour bar (look comes from CSS)
rep('''html += '<div style="position:sticky;top:0;z-index:2;background:var(--bg-elevated);padding:7px 10px;font-size:12px;font-weight:900;letter-spacing:1px;color:var(--text);border-radius:6px;margin:12px 0 4px;border-left:4px solid ' + (cat === 'SUPPLIES' ? '#7C3AED' : cat === 'NON-CHARGEABLES' ? '#D97706' : '#16A34A') + '" class="inv-cat-header" data-cat="' + escapeAttr(cat) + '">' + (catIcon[cat]||'📋') + ' ' + escapeHtml(cat) + ' <span''',
    '''html += '<div class="inv-cat-header" data-cat="' + escapeAttr(cat) + '">' + escapeHtml(({CHARGEABLES:'Chargeables','NON-CHARGEABLES':'Non-chargeables',SUPPLIES:'Supplies','ADD-ONS (OPTIONAL)':'Add-ons (optional)'})[cat] || cat) + ' <span''')

# header / bars follow the same numbers the progress box already computes
rep("if (phase !== 'Count In' && phase !== 'Count Out') { box.style.display = 'none'; if (btn) btn.textContent = 'Submit count →'; return; }",
    "if (phase !== 'Count In' && phase !== 'Count Out') { box.style.display = 'none'; if (btn) btn.textContent = 'Submit count →'; ivDecorate(phase, null, 0, 0); return; }")
rep("  if (!total) { box.style.display = 'none'; return; }\n  box.style.display = '';\n  const left = total - done, pct",
    "  if (!total) { box.style.display = 'none'; ivDecorate(phase, null, 0, 0); return; }\n  box.style.display = '';\n  const left = total - done, pct")
rep("  if (btn) btn.textContent = left ? 'Submit ' + phase + ' (' + left + ' left) →' : 'Submit ' + phase + ' ✓';\n}",
    "  if (btn) btn.textContent = left ? 'Submit ' + phase + ' (' + left + ' left) →' : 'Submit ' + phase + ' ✓';\n  ivDecorate(phase, sec, total, done);\n}")
JS = r'''
// ── fix-179: Count screen look (mockup). Display only — reads what invUpdateProgress counted. ──
function ivDecorate(phase, sec, total, done) {
  const title = document.getElementById('inv-title'); if (title) title.textContent = phase || 'Inventory count';
  const pill = document.getElementById('inv-hdr-count'); if (pill) pill.textContent = total ? done + ' / ' + total : '';
  const segs = document.getElementById('inv-segs');
  if (segs) segs.innerHTML = sec ? ['CHARGEABLES', 'NON-CHARGEABLES', 'SUPPLIES'].filter(k => sec[k]).map(k => '<i title="' + k + '"><b style="width:' + Math.round(sec[k].d / sec[k].t * 100) + '%"></b></i>').join('') : '';
  const left = total - done, counting = (phase === 'Count In' || phase === 'Count Out') && total > 0;
  const bb = document.getElementById('inv-blank-btn');
  if (bb) { bb.hidden = !counting || (!left && !state.invBlankOnly); bb.classList.toggle('on', !!state.invBlankOnly); bb.textContent = state.invBlankOnly ? 'Show all' : 'Only blank'; }
  const fab = document.getElementById('inv-next-fab'); if (fab) fab.classList.toggle('on', counting && left > 0 && state.currentScreen === 'screen-inventory');
  const btn = document.getElementById('inv-submit-btn'); if (btn) { btn.classList.toggle('iv-left', counting && left > 0); if (counting && left > 0) btn.textContent = left + ' left to count'; }
  const sv = document.getElementById('inv-saved-note'); if (sv) sv.style.display = phase && !(btn && btn.style.display === 'none') ? '' : 'none';
  document.querySelectorAll('#inv-items-list .inv-cat-header .inv-sec-left').forEach(el => { const x = sec && sec[el.dataset.sec]; el.textContent = x ? (x.d === x.t ? '· All ' + x.t + ' counted' : '· ' + x.d + ' / ' + x.t) : ''; });
  const hdr = document.querySelector('#screen-inventory .page-header'); if (hdr && hdr.offsetHeight) document.getElementById('screen-inventory').style.setProperty('--iv-top', hdr.offsetHeight + 'px');
}
'''
rep("// Next count box in the list (skips rows hidden by search). blankOnly: next empty one.", JS + "// Next count box in the list (skips rows hidden by search). blankOnly: next empty one.")
t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-17\d'", "BUILD_TAG = '2026-11-28-fix-179'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
