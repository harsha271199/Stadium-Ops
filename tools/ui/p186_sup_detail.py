"""fix-186: supervisor / manager detail screens = SupDetail.dc.html look.
- One shared new-style header (back square, red kicker, title) for: All Stands Live, Stand Status,
  Checkout & Inventory Tracker, Stand Transfer Record, Who has alerts on, Stand Requests.
- Stand Status: one compact table — Open · In · Mid · Xfer · Out · Close · Food per stand, green ✓
  done (tap = view), amber … in progress, grey – not done (tap = open it). Same tap actions.
- All Stands Live: tiles Open & OK / Need help / Not open yet, filter chips, one row per stand with a
  reason pill (Short staff 2 of 4 here, Past shift end, Not open yet). Tap a stand to see its people and
  the same Clock out button (same reason prompt, same records). Reads today's schedule to know who is
  expected — read only.
- Checkout & Inventory Tracker: tinted count tiles, pill filters, clean cards (same buttons)."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=22: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

CSS = r'''
  /* fix-186: shared new header for detail screens */
  .screen.nh .page-header{background:var(--bg-card);border-bottom:1px solid var(--border);padding:14px 16px;gap:12px;align-items:center}
  .screen.nh .page-header .back-btn{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);display:flex;align-items:center;justify-content:center;font-size:0;padding:0}
  .screen.nh .page-header .back-btn::after{content:none;display:none}
  .screen.nh .page-header .back-btn svg{width:22px;height:22px}
  .screen.nh .page-header > div:nth-child(2){flex:1;min-width:0;display:flex;flex-direction:column-reverse}
  .screen.nh .page-title{font-size:20px!important;font-weight:800;line-height:1.15;color:var(--text)}
  .screen.nh .page-sub{font-size:13px;font-weight:700;color:#C8102E;margin:0 0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  [data-theme="dark"] .screen.nh .page-sub{color:#FF8A9A}
  .screen.nh .content{padding:16px;max-width:760px;margin:0 auto;width:100%;box-sizing:border-box}
  .screen.nh .chip-row .chip{border-radius:999px;min-height:40px;font-size:14px;font-weight:800;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);margin:0}
  .screen.nh .chip-row .chip.selected{background:#16181D;border-color:#16181D;color:#fff}
  [data-theme="dark"] .screen.nh .chip-row .chip.selected{background:#fff;border-color:#fff;color:#16181D}
  .screen.nh .chip-row{gap:8px;flex-wrap:wrap}
  .screen.nh .status-summary-grid{gap:8px}
  .screen.nh .status-summary-card{border:0;border-radius:14px;box-shadow:none;background:var(--bg-elevated);padding:12px;text-align:left}
  .screen.nh .status-summary-card .n{font-size:24px;font-weight:800}
  .screen.nh .status-summary-card .t{font-size:12px;font-weight:700;color:var(--text-2)}
  .screen.nh .status-filter-row{border-radius:14px;background:var(--bg-card);border:1px solid var(--border);padding:12px 14px}
  /* Stand Status table */
  .ss-table{background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:6px 12px}
  .ss-row{display:grid;grid-template-columns:minmax(0,1fr) repeat(7,34px);gap:4px;align-items:center;padding:8px 0;border-top:1px solid var(--border)}
  .ss-row.ss-head{border-top:0;padding:8px 0 4px}
  .ss-head span{font-size:11px;font-weight:800;color:var(--text-2);text-align:center}
  .ss-head span:first-child{text-align:left}
  .ss-name{min-width:0}.ss-name b{display:block;font-size:15px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .ss-name small{display:block;font-size:11px;color:var(--text-2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .ss-c{width:34px;height:34px;border-radius:9px;border:0;display:flex;align-items:center;justify-content:center;font-size:15px;font-weight:800;cursor:pointer;padding:0;font-family:inherit}
  .ss-c.ok{background:#E7F6EC;color:#15803D}.ss-c.run{background:#FDF1E3;color:#8A4205}.ss-c.no{background:var(--bg-elevated);color:var(--text-3)}
  [data-theme="dark"] .ss-c.ok{background:rgba(22,163,74,.2);color:#6EE7A0}[data-theme="dark"] .ss-c.run{background:rgba(217,119,6,.2);color:#F7C58A}
  .ss-legend{font-size:12px;color:var(--text-2);margin:10px 2px 0}
  /* All Stands Live */
  .al-tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:12px}
  .al-tile{border-radius:14px;padding:12px;border:0;text-align:left;font-family:inherit;cursor:pointer}
  .al-tile b{display:block;font-size:24px;font-weight:800}.al-tile span{font-size:12px;font-weight:700}
  .al-tile.ok{background:#E7F6EC;color:#15803D}.al-tile.bad{background:#FDECEE;color:#9B0C24}.al-tile.idle{background:var(--bg-elevated);color:var(--text-2)}
  [data-theme="dark"] .al-tile.ok{background:rgba(22,163,74,.18);color:#6EE7A0}[data-theme="dark"] .al-tile.bad{background:rgba(200,16,46,.2);color:#FF8A9A}
  .al-list{background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:0 14px}
  .al-row{border-top:1px solid var(--border)}.al-row:first-child{border-top:0}
  .al-top{display:flex;align-items:center;gap:10px;width:100%;background:none;border:0;padding:12px 0;text-align:left;color:var(--text);font-family:inherit;cursor:pointer;min-height:56px}
  .al-top b{display:block;font-size:15px;font-weight:800}.al-top small{display:block;font-size:13px;color:var(--text-2);margin-top:2px}
  .al-pill{margin-left:auto;flex:none;font-size:12px;font-weight:800;padding:4px 10px;border-radius:999px}
  .al-pill.bad{background:#FDECEE;color:#9B0C24}.al-pill.warn{background:#FDF1E3;color:#8A4205}.al-pill.ok{background:#E7F6EC;color:#15803D}.al-pill.idle{background:var(--bg-elevated);color:var(--text-2)}
  .al-people{padding:0 0 12px}
  .al-p{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 0;border-top:1px dashed var(--border)}
  .al-p .nm{font-size:14px;font-weight:700}.al-p .mt{font-size:12px;color:var(--text-2)}.al-p .fl{font-size:12px;font-weight:800;color:#B45309}.al-p .fl.bad{color:#B91C1C}
  .al-p button{flex:none;min-height:40px;padding:0 14px;border-radius:10px;border:1px solid #C8102E;background:var(--bg-card);color:#C8102E;font-weight:800;font-family:inherit;cursor:pointer}
  .al-empty{font-size:14px;color:var(--text-2);padding:16px 0}
  /* Inventory tracker cards */
  #invt-list .card{border:1px solid var(--border)!important;border-left:1px solid var(--border)!important;border-radius:16px;box-shadow:none;padding:14px!important}
  #invt-list .card span[style*="border-radius:6px"]{border-radius:999px!important;padding:5px 10px!important;font-size:12px!important}
  #invt-list .btn{border-radius:12px!important;min-height:40px;font-weight:800!important;box-shadow:none}
  #invt-list .btn-primary{background:#16181D!important;border-color:#16181D!important;color:#fff!important}
  #invt-search{border-radius:12px;min-height:48px}
  .screen.nh .page-sub{padding-right:96px}
  #screen-inv-tracker #invt-summary{grid-template-columns:repeat(2,1fr)}
  @media(min-width:700px){#screen-inv-tracker #invt-summary{grid-template-columns:repeat(4,1fr)}}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

rep('<div><div class="page-title">Checkout &amp; Inventory Tracker</div><div class="page-sub">Today · Count In / Count Out · boxes received at the exit table</div></div>',
    '<div><div class="page-title">Checkout &amp; Inventory Tracker</div><div class="page-sub">Today · Count In / Out · boxes</div></div>')
rep('<div><div class="page-title">All Stands Live</div><div class="page-sub">All stands · Auto-refresh 15s · Clock-out available</div></div>',
    '<div><div class="page-title">All Stands Live</div><div class="page-sub">All stands · live</div></div>')

# Stand Status: one compact table (same tap actions)
m = re.search(r"  // Use original indexes because deep-link handlers reference state\._checksData\.\n  el\.innerHTML = visible\.map\(s => \{.*?\n  \}\)\.join\(''\);\n\}", t, re.S)
if not m: raise SystemExit('checks list block')
OKI = SV('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 16)
t = t[:m.start()] + r'''  // fix-186: compact table — same actions (done = view, not done = open the task).
  const shortName = n => { const mm = String(n).match(/^(DFA\s+\d+|\d{2,4}[A-Z]?)\b/); return mm ? [mm[1], String(n).slice(mm[1].length).trim()] : [String(n), '']; };
  const cell = (entry, active, idx, key, who) => entry ? '<button type="button" class="ss-c ok" title="Done by ' + escapeAttr(entry.submitted_by || '') + '" onclick="showCheckDetail(' + idx + ',\'' + key + '\')">''' + OKI + r'''</button>'
    : active ? '<span class="ss-c run" title="In progress by ' + escapeAttr(active.person_name || '') + '">…</span>'
    : '<button type="button" class="ss-c no" aria-label="' + key + ' not done — open" onclick="supervisorOpenStandTask(' + idx + ',\'' + key + '\')">–</button>';
  el.innerHTML = '<div class="ss-table"><div class="ss-row ss-head"><span>Stand</span><span>Open</span><span>In</span><span>Mid</span><span>Xfer</span><span>Out</span><span>Close</span><span>Food</span></div>' + visible.map(s => {
    const idx = (state._checksData || stands).indexOf(s);
    const fs = foodSafetyProgress(s.foodSafety), nm = shortName(s.stand);
    const food = fs.state === 'complete' ? '<button type="button" class="ss-c ok" title="' + escapeAttr(fs.label) + '" onclick="supervisorOpenStandTask(' + idx + ',\'foodSafety\')">''' + OKI + r'''</button>'
      : '<button type="button" class="ss-c ' + (fs.state === 'partial' ? 'run' : 'no') + '" title="' + escapeAttr(fs.label) + '" onclick="supervisorOpenStandTask(' + idx + ',\'foodSafety\')">' + (fs.state === 'partial' ? '…' : '–') + '</button>';
    return '<div class="ss-row"><span class="ss-name"><b>' + escapeHtml(nm[0]) + '</b>' + (nm[1] ? '<small>' + escapeHtml(nm[1]) + '</small>' : '') + '</span>' +
      cell(s.opening, s.openingActive, idx, 'opening') + cell(s.countIn, s.countInActive, idx, 'countIn') + cell(s.during, s.duringActive, idx, 'during') +
      cell(s.transfer, s.transferActive, idx, 'transfer') + cell(s.countOut, s.countOutActive, idx, 'countOut') + cell(s.closing, s.closingActive, idx, 'closing') + food + '</div>';
  }).join('') + '</div><div class="ss-legend">Green = done (tap to view) · Amber = in progress · Grey = not done yet (tap to open it)</div>';
}''' + t[m.end():]
rep('''    <div class="status-summary-card"><div class="n">${total}</div><div class="t">Active stands</div></div>
    <div class="status-summary-card"><div class="n" style="color:#00A651">${complete}</div><div class="t">Fully complete</div></div>
    <div class="status-summary-card"><div class="n" style="color:#D97706">${foodNeeds}</div><div class="t">Food Safety needs work</div></div>`;''',
    '''    <div class="status-summary-card"><div class="n">${total}</div><div class="t">Stands today</div></div>
    <div class="status-summary-card" style="background:#E7F6EC"><div class="n" style="color:#15803D">${complete}</div><div class="t" style="color:#15803D">All done</div></div>
    <div class="status-summary-card" style="background:#FDF1E3"><div class="n" style="color:#8A4205">${foodNeeds}</div><div class="t" style="color:#8A4205">Food Safety to do</div></div>`;''')

# All Stands Live: stand-level view (+ same clock-out)
m = re.search(r"async function loadAllStandsLive\(\) \{\n.*?\n  document\.getElementById\('all-live-list'\)\.innerHTML = html;\n\}", t, re.S)
if not m: raise SystemExit('loadAllStandsLive')
t = t[:m.start()] + r'''async function loadAllStandsLive() {
  const day = stadiumDay();
  const [res, sched] = await Promise.all([api('getLiveStatus', {}),
    sb('schedule?event_date=eq.' + day + '&or=(is_test.is.null,is_test.eq.false)&select=location,employee_id,role').catch(() => null)]);
  if (!res.ok) return;
  const byStand = res.byStand || {};
  state._liveWorkers = [];
  const expected = {};
  (Array.isArray(sched) ? sched : []).forEach(r => { const l = String(r.location || '').trim(); if (!l || /supervisor|manager/i.test(String(r.role || ''))) return; (expected[l] = expected[l] || new Set()).add(String(r.employee_id || '')); });
  const names = [...new Set(Object.keys(byStand).concat(Object.keys(expected)))].sort((a, b) => a.localeCompare(b, undefined, {numeric: true}));
  const rows = names.map(stand => {
    const workers = byStand[stand] || [], exp = expected[stand] ? expected[stand].size : 0;
    const here = workers.length, brk = workers.filter(w => w.onBreak).length;
    const late = workers.filter(w => w.hoursOverdue !== null && w.hoursOverdue !== undefined && w.hoursOverdue >= 2).length;
    const kind = !here ? 'idle' : (late || (exp && here < exp)) ? 'bad' : 'ok';
    const pill = !here ? ['Not open yet', 'idle'] : late ? [late + ' past shift end', 'bad'] : (exp && here < exp) ? ['Short staff', 'warn'] : ['OK', 'ok'];
    const idxs = workers.map(w => state._liveWorkers.push({ empId: w.empId, name: w.name, stand, hoursOverdue: w.hoursOverdue }) - 1);
    return { stand, workers, idxs, exp, here, brk, kind, pill };
  });
  const cnt = k => rows.filter(r => r.kind === k).length;
  const f = state._liveFilter || 'all';
  state._liveOpen = state._liveOpen || {};
  const list = rows.filter(r => f === 'all' || r.kind === f);
  const tile = (k, n, l) => '<button type="button" class="al-tile ' + k + '" onclick="state._liveFilter=state._liveFilter===\'' + k + '\'?\'all\':\'' + k + '\';loadAllStandsLive()"><b>' + n + '</b><span>' + l + '</span></button>';
  const chip = (k, l) => '<button class="chip' + (f === k ? ' selected' : '') + '" onclick="state._liveFilter=\'' + k + '\';loadAllStandsLive()">' + l + '</button>';
  let html = '<div class="al-tiles">' + tile('ok', cnt('ok'), 'Open &amp; OK') + tile('bad', cnt('bad'), 'Need help') + tile('idle', cnt('idle'), 'Not open yet') + '</div>' +
    '<div class="chip-row" style="margin-bottom:12px">' + chip('all', 'All ' + rows.length) + chip('bad', 'Need help') + chip('ok', 'Open') + chip('idle', 'Not open') + '</div>';
  if (!rows.length) { document.getElementById('all-live-list').innerHTML = html + '<div class="al-list"><div class="al-empty">No one is scheduled or checked in today yet.</div></div>'; return; }
  html += '<div class="al-list">' + (list.length ? list.map(r => {
    const open = !!state._liveOpen[r.stand];
    const sub = (r.exp ? r.here + ' of ' + r.exp + ' here' : r.here + ' here') + (r.brk ? ' · ' + r.brk + ' on break' : '');
    let h = '<div class="al-row"><button type="button" class="al-top" onclick="state._liveOpen[' + escapeAttr(JSON.stringify(r.stand)) + ']=!state._liveOpen[' + escapeAttr(JSON.stringify(r.stand)) + '];loadAllStandsLive()"><span style="min-width:0"><b>' + escapeHtml(r.stand) + '</b><small>' + sub + '</small></span><span class="al-pill ' + r.pill[1] + '">' + r.pill[0] + '</span></button>';
    if (open) h += '<div class="al-people">' + (r.workers.length ? r.workers.map((w, j) => {
      const over = w.hoursOverdue !== null && w.hoursOverdue !== undefined && w.hoursOverdue >= 2, very = over && w.hoursOverdue >= 5;
      return '<div class="al-p"><div><div class="nm">' + escapeHtml(w.name) + (w.onBreak ? ' · on break' : '') + '</div><div class="mt">since ' + fmtTime(w.since) + '</div>' +
        (over ? '<div class="fl' + (very ? ' bad' : '') + '">' + Math.round(w.hoursOverdue) + 'h past scheduled end' + (very ? ' — likely forgot to clock out' : '') + '</div>' : '') +
        '</div><button type="button" onclick="supervisorClockOut(' + r.idxs[j] + ')">Clock out</button></div>';
    }).join('') : '<div class="al-empty" style="padding:8px 0">Nobody has started here yet.</div>') + '</div>';
    return h + '</div>';
  }).join('') : '<div class="al-empty">No stands in this view.</div>') + '</div>';
  document.getElementById('all-live-list').innerHTML = html;
}''' + t[m.end():]

JS = r'''
// ── fix-186: shared new header for detail screens ──
(function () { const ids = ['screen-all-live', 'screen-all-checks', 'screen-inv-tracker', 'screen-transfer-record', 'screen-alerts-check', 'screen-stand-requests'];
  const go = () => ids.forEach(id => { const s = document.getElementById(id); if (!s) return; s.classList.add('nh');
    const b = s.querySelector('.page-header .back-btn'); if (b && b.textContent.trim() === '←') b.innerHTML = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>';
    if (typeof ltStripEmoji === 'function') { ltStripEmoji(s.querySelector('.content')); let busy = false; new MutationObserver(() => { if (busy) return; busy = true; try { ltStripEmoji(s.querySelector('.content')); } finally { busy = false; } }).observe(s, { childList: true, subtree: true, characterData: true }); } });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go(); })();
'''
rep("function goAllStandsLive() { showScreen('screen-all-live'); }", JS + "function goAllStandsLive() { showScreen('screen-all-live'); }")
t2 = re.sub(r"BUILD_TAG = '2026-11-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-11-30-fix-186'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
