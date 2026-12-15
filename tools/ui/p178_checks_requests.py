"""fix-178: Checks + Requests screens = approved mockups (Checks.dc.html, Requests.dc.html).
Same buttons, ids and functions. Checks: progress bar card, one flat list, line icons,
status chips (Done / Do now / Add / Not yet). Requests: red My Stand Order card with
Stock / Food / IT shortcuts, live "Open now" card (same reads as the full list),
"Done today" line, line icons on every other row."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

SV = lambda d, w=22: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
OK = SV('<path d="M5 12.5l4.5 4.5L19 7.5"/>')
CHEV_L = SV('<path d="M15 18l-6-6 6-6"/>', 20)
CHEV_R = SV('<path d="M9 18l6-6-6-6"/>', 20)
I = {
 'opening': SV('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v2h6V3M9 12l2 2 4-4"/>'),
 'countin': SV('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 3v2h6V3M9 10h6M9 14h6M9 18h3"/>'),
 'during': SV('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 'transfer': SV('<path d="M4 8h13l-3-3M20 16H7l3 3"/>'),
 'waste': SV('<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v6M14 11v6"/>'),
 'countout': SV('<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'),
 'closing': SV('<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>'),
 'cart': SV('<path d="M3 4h2l2.4 10.2a1 1 0 0 0 1 .8h8.9a1 1 0 0 0 1-.8L20 7H6"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>', 24),
 'list': SV('<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>'),
 'box': SV('<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'),
 'wrench': SV('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-.5-.5-2.5z"/>'),
 'give': SV('<path d="M4 8h13l-3-3M20 16H7l3 3"/>'),
 'inbox': SV('<path d="M4 13l2-8h12l2 8v6H4z"/><path d="M4 13h5l1 2h4l1-2h5"/>'),
 'refund': SV('<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M7 10v4M17 10v4"/>'),
 'bolt': SV('<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
 'key': SV('<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/>'),
 'plus': SV('<path d="M12 5v14M5 12h14"/>'),
 'receipt': SV('<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>'),
 'tool': SV('<path d="M14 6l4 4M3 21l9-9M12 12l3-3 3 3-3 3z"/>'),
}

# ---------- CSS ----------
CSS = r'''
  /* fix-178: sub-screen header (mockup) */
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-header{background:var(--bg-card);border-bottom:1px solid var(--border);padding:14px 16px;gap:12px;align-items:center}
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-header .back-btn{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);display:flex;align-items:center;justify-content:center;font-size:0;padding:0}
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-header .back-btn::after{content:none;display:none}
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-header .back-btn svg{width:22px;height:22px;flex:none}
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-header > div:last-child{display:flex;flex-direction:column-reverse;min-width:0}
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-title{font-size:22px;font-weight:800;line-height:1.15;color:var(--text)}
  :is(#screen-submenu-checks,#screen-submenu-requests) .page-sub{font-size:13px;font-weight:700;color:#C8102E;margin:0 0 2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  [data-theme="dark"] :is(#screen-submenu-checks,#screen-submenu-requests) .page-sub{color:#FF8A9A}
  :is(#screen-submenu-checks,#screen-submenu-requests) .content{padding:16px;max-width:720px;margin:0 auto;width:100%;box-sizing:border-box}
  /* Checks */
  #screen-submenu-checks #checks-stand-picker select{width:100%;min-height:48px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-size:16px;font-weight:700;padding:0 12px;margin-bottom:12px}
  #screen-submenu-checks .chk-progress{background:var(--bg-card);border:1px solid var(--border)!important;border-radius:16px;padding:16px;margin-bottom:12px;font-weight:400}
  #screen-submenu-checks .ck-top{display:flex;justify-content:space-between;gap:8px;font-size:16px;font-weight:800;color:var(--text)}
  #screen-submenu-checks .ck-bar{height:10px;border-radius:99px;background:var(--bg-elevated);margin:10px 0 8px;overflow:hidden}
  #screen-submenu-checks .ck-bar i{display:block;height:100%;background:#16A34A;border-radius:99px;transition:width .3s}
  #screen-submenu-checks .ck-sub{font-size:13px;color:var(--text-2);line-height:1.35}
  #screen-submenu-checks .chk-step,#screen-submenu-checks .chk-step.now,#screen-submenu-checks .chk-step.done{border:0;box-shadow:none;background:none;padding:0;margin:0;opacity:1}
  #screen-submenu-checks .chk-step-h{display:none}
  #screen-submenu-checks .chk-task{display:flex;align-items:center;gap:12px;min-height:76px;padding:14px;margin:0 0 12px;border-radius:16px;border:1px solid var(--border);background:var(--bg-card)}
  #screen-submenu-checks .chk-task.chk-opt{border:1px dashed var(--border-strong);background:var(--bg-card)}
  #screen-submenu-checks .chk-task.ok{border:1px solid var(--border);background:var(--bg-card)}
  #screen-submenu-checks .chk-task.next{border:2px solid #C8102E;padding:13px}
  #screen-submenu-checks .chk-task > div{flex:1;min-width:0}
  #screen-submenu-checks .chk-ic{width:44px;height:44px;min-width:44px;border-radius:12px;background:var(--bg-elevated);color:var(--text);display:flex;align-items:center;justify-content:center;font-size:0}
  #screen-submenu-checks .chk-ic .i-ok{display:none}
  #screen-submenu-checks .chk-task.ok .chk-ic{background:#16A34A;color:#fff}
  #screen-submenu-checks .chk-task.ok .chk-ic .i-ok{display:block}
  #screen-submenu-checks .chk-task.ok .chk-ic .i-base{display:none}
  #screen-submenu-checks .chk-task.next .chk-ic{background:#FDECEF;color:#C8102E}
  #screen-submenu-checks .chk-task.chk-opt .chk-ic{background:#E6EDFB;color:#163E91}
  [data-theme="dark"] #screen-submenu-checks .chk-task.next .chk-ic{background:rgba(200,16,46,.2);color:#FF8A9A}
  [data-theme="dark"] #screen-submenu-checks .chk-task.chk-opt .chk-ic{background:rgba(59,130,246,.18);color:#9DB8FF}
  #screen-submenu-checks .chk-tl{font-size:17px;font-weight:800;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  #screen-submenu-checks .chk-tag{font-size:11px;font-weight:800;letter-spacing:.03em;text-transform:uppercase;padding:2px 7px;border-radius:6px;background:var(--bg-elevated);color:var(--text-2)}
  #screen-submenu-checks .chk-tag:not(.chk-tag-opt){display:none}
  #screen-submenu-checks .chk-ts{font-size:14px;font-weight:600;color:var(--text-2);margin-top:3px;line-height:1.3}
  #screen-submenu-checks .chk-task.ok .chk-ts{color:#15803D}
  #screen-submenu-checks .chk-task.next .chk-ts{color:#C8102E}
  [data-theme="dark"] #screen-submenu-checks .chk-task.ok .chk-ts{color:#6EE7A0}
  [data-theme="dark"] #screen-submenu-checks .chk-task.next .chk-ts{color:#FF8A9A}
  #screen-submenu-checks .chk-chip{flex:none;font-size:13px;font-weight:800;padding:6px 11px;border-radius:99px;background:var(--bg-elevated);color:var(--text-2);white-space:nowrap}
  #screen-submenu-checks .chk-chip.c-done{background:#E7F6EC;color:#15803D}
  #screen-submenu-checks .chk-chip.c-now{background:#C8102E;color:#fff}
  #screen-submenu-checks .chk-chip.c-add{background:#E6EDFB;color:#163E91}
  [data-theme="dark"] #screen-submenu-checks .chk-chip.c-done{background:rgba(22,163,74,.2);color:#6EE7A0}
  [data-theme="dark"] #screen-submenu-checks .chk-chip.c-add{background:rgba(59,130,246,.18);color:#9DB8FF}
  /* Requests */
  #screen-order .ord-sec{scroll-margin-top:84px}
  #screen-submenu-requests .rq-order{display:block!important;background:#C8102E;border-radius:18px;padding:16px;margin-bottom:12px;color:#fff}
  #screen-submenu-requests .rq-order[style*="display: none"],#screen-submenu-requests .rq-order[style*="display:none"]{display:none!important}
  #screen-submenu-requests .rq-o-top{display:flex;align-items:center;gap:12px;width:100%;background:none;border:0;color:#fff;font-family:inherit;text-align:left;cursor:pointer;padding:0;min-height:52px}
  #screen-submenu-requests .rq-o-ic{width:48px;height:48px;min-width:48px;border-radius:14px;background:rgba(255,255,255,.18);display:flex;align-items:center;justify-content:center}
  #screen-submenu-requests .rq-o-t{font-size:20px;font-weight:800;line-height:1.15}
  #screen-submenu-requests .rq-o-s{font-size:14px;color:#FBE3E7;margin-top:2px}
  #screen-submenu-requests #req-hub-order-tag{display:none;font-size:11px;font-weight:800;background:#FFC72C;color:#16181D;border-radius:6px;padding:2px 6px;margin-left:6px;vertical-align:middle}
  #screen-submenu-requests #req-hub-order-tag.on{display:inline-block}
  #screen-submenu-requests .rq-tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:12px}
  #screen-submenu-requests .rq-tile{background:rgba(255,255,255,.14);border:0;border-radius:12px;color:#fff;text-align:left;padding:10px;min-height:72px;font-family:inherit;cursor:pointer;display:flex;flex-direction:column;gap:3px}
  #screen-submenu-requests .rq-tile b{font-size:15px;font-weight:800}
  #screen-submenu-requests .rq-tile span{font-size:12px;line-height:1.3;color:#FBE3E7}
  #screen-submenu-requests #rq-open{display:block;width:100%}
  #screen-submenu-requests .rq-card{width:100%;max-width:none;box-sizing:border-box;background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:16px;margin-bottom:12px}
  #screen-submenu-requests .rq-h{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:10px}
  #screen-submenu-requests .rq-h b{font-size:16px;font-weight:800}
  #screen-submenu-requests .rq-h span{font-size:13px;color:var(--text-2)}
  #screen-submenu-requests .rq-item{display:block;width:100%;text-align:left;font-family:inherit;color:var(--text);background:var(--bg-elevated);border:0;border-radius:12px;padding:12px;margin-bottom:10px;cursor:pointer}
  #screen-submenu-requests .rq-row{display:flex;justify-content:space-between;align-items:center;gap:8px}
  #screen-submenu-requests .rq-tag{font-size:12px;font-weight:800;padding:3px 8px;border-radius:6px}
  #screen-submenu-requests .rq-tag.k-stock{background:#FDECEF;color:#9B0C24}
  #screen-submenu-requests .rq-tag.k-kitchen{background:#FDF1E3;color:#8A4205}
  #screen-submenu-requests .rq-tag.k-it{background:#E6EDFB;color:#163E91}
  #screen-submenu-requests .rq-pill{font-size:12px;font-weight:800;padding:3px 9px;border-radius:99px;background:#FDECEF;color:#9B0C24}
  #screen-submenu-requests .rq-pill.way{background:#FEF3C7;color:#8A4205}
  #screen-submenu-requests .rq-what{font-size:16px;font-weight:700;margin:8px 0 10px;line-height:1.3;word-break:break-word}
  #screen-submenu-requests .rq-what *{font-size:inherit!important;font-weight:inherit!important;color:inherit!important}
  #screen-submenu-requests .rq-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}
  #screen-submenu-requests .rq-steps i{display:block;height:5px;border-radius:99px;background:var(--border-strong)}
  #screen-submenu-requests .rq-steps i.on{background:#16A34A}
  #screen-submenu-requests .rq-steps span{font-size:12px;font-weight:600;color:var(--text-2);margin-top:4px;display:block}
  #screen-submenu-requests .rq-steps span.on{color:var(--text);font-weight:700}
  #screen-submenu-requests .rq-foot{font-size:13px;color:var(--text-2);margin-top:10px}
  #screen-submenu-requests .rq-foot.late{color:#C8102E;font-weight:700}
  [data-theme="dark"] #screen-submenu-requests .rq-foot.late{color:#FF8A9A}
  #screen-submenu-requests .rq-more{width:100%;min-height:48px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-size:15px;font-weight:800;font-family:inherit;cursor:pointer}
  #screen-submenu-requests .rq-empty{font-size:14px;color:var(--text-2);padding:4px 0 2px}
  #screen-submenu-requests .rq-done{display:flex;align-items:center;gap:12px;width:100%;text-align:left;font-family:inherit;color:var(--text);background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:12px 14px;margin-bottom:12px;cursor:pointer;min-height:64px}
  #screen-submenu-requests .rq-done .rq-d-ic{width:36px;height:36px;border-radius:10px;background:#E7F6EC;color:#15803D;display:flex;align-items:center;justify-content:center}
  #screen-submenu-requests .rq-done b{display:block;font-size:16px}
  #screen-submenu-requests .rq-done small{font-size:13px;color:var(--text-2)}
  [data-theme="dark"] #screen-submenu-requests .rq-tag.k-stock,[data-theme="dark"] #screen-submenu-requests .rq-pill{background:rgba(200,16,46,.2);color:#FF8A9A}
  [data-theme="dark"] #screen-submenu-requests .rq-tag.k-kitchen,[data-theme="dark"] #screen-submenu-requests .rq-pill.way{background:rgba(217,119,6,.2);color:#F7C58A}
  [data-theme="dark"] #screen-submenu-requests .rq-tag.k-it{background:rgba(59,130,246,.18);color:#9DB8FF}
  [data-theme="dark"] #screen-submenu-requests .rq-done .rq-d-ic{background:rgba(22,163,74,.2);color:#6EE7A0}
  #screen-submenu-requests .request-primary-note{font-size:12px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--text-2);margin:18px 2px 8px;background:none;border:0;padding:0}
  #screen-submenu-requests .sub-menu-btn:not(.rq-order){display:flex;align-items:center;gap:12px;width:100%;min-height:72px;border-radius:16px;border:1px solid var(--border)!important;border-left:1px solid var(--border)!important;background:var(--bg-card);box-shadow:none;padding:12px 14px;margin:0 0 10px;text-align:left}
  #screen-submenu-requests #rs-granted-btn{background:#FFFBEB!important;border-color:#F5D58A!important}
  [data-theme="dark"] #screen-submenu-requests #rs-granted-btn{background:rgba(245,158,11,.12)!important}
  #screen-submenu-requests .sub-menu-btn:not(.rq-order) .smb-icon{width:44px;height:44px;min-width:44px;border-radius:12px;background:var(--bg-elevated);color:var(--text);display:flex;align-items:center;justify-content:center;font-size:0}
  #screen-submenu-requests .sub-menu-btn:not(.rq-order) .smb-label{font-size:16px;font-weight:800;color:var(--text)}
  #screen-submenu-requests .sub-menu-btn:not(.rq-order) .smb-sub{font-size:13px;color:var(--text-2);margin-top:2px}
  #screen-submenu-requests .request-more{border:1px solid var(--border);border-radius:16px;background:var(--bg-card);padding:0 14px;margin:6px 0 12px}
  #screen-submenu-requests .request-more summary{min-height:56px;font-size:16px;display:flex;align-items:center;justify-content:space-between;gap:8px;font-weight:800;cursor:pointer}
  #screen-submenu-requests .request-more[open] summary{border-bottom:1px solid var(--border);margin-bottom:10px}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# ---------- Checks markup ----------
a = t.index('<div class="screen" id="screen-submenu-checks">'); b = t.index('<!-- ============ SUB-MENU: REQUESTS', a)
blk = t[a:b]; orig = blk
def brep(old, new, cnt=1):
    global blk
    n = blk.count(old)
    if n != cnt: raise SystemExit(f'checks anchor count {n}: {old[:80]!r}')
    blk = blk.replace(old, new)
brep('onclick="goRoleHome()">←</div>', 'onclick="goRoleHome()">' + CHEV_L + '</div>')
brep('<div class="page-title">📋 Checks</div>', '<div class="page-title">Checks</div>')
for task, emo in [('opening', '✅'), ('countin', '📋'), ('during', '🟡'), ('transfer', '🚚'), ('waste', '🗑️'), ('countout', '📋'), ('closing', '🌙')]:
    m = re.search(r'data-task="' + task + r'"[^>]*><span class="chk-ic">' + re.escape(emo) + '</span>', blk)
    if not m: raise SystemExit('icon ' + task)
    s = m.group(0).replace('<span class="chk-ic">' + emo + '</span>',
        '<span class="chk-ic"><span class="i-base">' + I[task] + '</span><span class="i-ok">' + OK + '</span></span>')
    blk = blk[:m.start()] + s + blk[m.end():]
brep('<span class="chk-go">›</span>', '<span class="chk-chip"></span>', 7)
brep('<span class="chk-tag chk-tag-opt">only if needed</span>', '<span class="chk-tag chk-tag-opt">If needed</span>', 2)
brep('<div class="chk-ts">Dropped · spoiled · thrown away</div>', '<div class="chk-ts" id="checks-status-waste">Dropped · spoiled · thrown away</div>')
t = t[:a] + blk + t[b:]

# Checks status text: plain words, colour from the row state (no ❌ / ✅ emoji)
rep('''function setStandWorkStatus(elId, entry, activeEntry, notDoneText) {
  const el = document.getElementById(elId);
  if (!el) return;''', '''function ckFirst(n) { n = String(n || '').trim(); if (!n) return 'someone'; if (n.includes(',')) n = n.split(',')[1].trim() || n.split(',')[0]; return n.split(/\s+/)[0]; }
const CK_DESC = {'checks-status-opening':'Before doors open','checks-status-countin':'Count every line before you sell','checks-status-during':'Mid-game · includes alcohol policy','checks-status-countout':'After your last sale','checks-status-closing':'Last thing before you leave'};
function setStandWorkStatus(elId, entry, activeEntry, notDoneText) {
  const el = document.getElementById(elId);
  if (!el) return;
  if (/^checks-status-/.test(elId)) {
    if (entry) { const tm = new Date(entry.created_at).toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'});
      el.textContent = 'Done ' + tm + ' by ' + ckFirst(entry.submitted_by); el.style.color = ''; return; }
    if (activeEntry) { const ageMin = Math.max(0, Math.round((Date.now() - new Date(activeEntry.started_at).getTime()) / 60000));
      el.textContent = 'In progress by ' + ckFirst(activeEntry.person_name) + ' · ' + ageMin + 'm'; el.style.color = '#B45309'; return; }
    el.textContent = CK_DESC[elId] || notDoneText || 'Not done yet'; el.style.color = ''; return;
  }''')
rep('''    } else {
      el.innerHTML = '❌ ' + p[1];
      el.style.color = '#DC2626';
    }
  });''', '''    } else if (CK_DESC[p[0]] || p[0] === 'checks-status-transfer') {
      el.textContent = CK_DESC[p[0]] || 'None logged · fine if nothing moved';
      el.style.color = '';
    } else {
      el.innerHTML = '❌ ' + p[1];
      el.style.color = '#DC2626';
    }
  });''')
rep("tr.textContent='None logged — fine if nothing moved'; tr.style.color='var(--text-2)';", "tr.textContent='None logged · fine if nothing moved'; tr.style.color='';")
rep('''  const n = order.filter(k => done[k]).length, el = document.getElementById('chk-progress');
  if (el) { el.innerHTML = n === order.length ? '🎉 All 5 done for today — great job!' : '<b>' + n + ' of 5 done</b> · Next: ' + ({opening:'Opening Checklist',countin:'Count In',during:'During-Event Check',countout:'Count Out',closing:'Closing Checklist'})[next]; el.style.borderColor = n === order.length ? '#16A34A' : '#F59E0B'; }''',
'''  const n = order.filter(k => done[k]).length, el = document.getElementById('chk-progress');
  if (el) { el.innerHTML = '<div class="ck-top"><span>' + (n === order.length ? 'All done for today' : 'Tonight’s progress') + '</span><span>' + n + ' of 5 done</span></div><div class="ck-bar"><i style="width:' + Math.round(n / order.length * 100) + '%"></i></div><div class="ck-sub">' + (n === order.length ? 'Great job. Everything for today is in.' : 'Next: ' + ({opening:'Opening Checklist',countin:'Count In',during:'During-Event Check',countout:'Count Out',closing:'Closing Checklist'})[next] + '. Transfers and Wastage are only needed if something moved or was thrown out.') + '</div>'; el.style.borderColor = ''; }
  document.querySelectorAll('#screen-submenu-checks .chk-task').forEach(b => { const k = b.dataset.task, c = b.querySelector('.chk-chip'); if (!c) return;
    const opt = k === 'transfer' || k === 'waste', isDone = opt ? (k === 'transfer' && !!s.transfer) : !!done[k];
    if (k === 'transfer') b.classList.toggle('ok', isDone);
    c.className = 'chk-chip ' + (isDone ? 'c-done' : k === next ? 'c-now' : opt ? 'c-add' : '');
    c.textContent = isDone ? 'Done' : k === next ? 'Do now' : opt ? 'Add' : 'Not yet'; });''')
rep('<div id="chk-progress" class="chk-progress">Your shift has 3 steps — do them in order.</div>',
    '<div id="chk-progress" class="chk-progress"><div class="ck-top"><span>Tonight’s progress</span><span>…</span></div><div class="ck-bar"><i style="width:0"></i></div><div class="ck-sub">Checking your stand…</div></div>')

# ---------- Requests markup ----------
a = t.index('<div class="screen" id="screen-submenu-requests">'); b = t.index('<!-- ============ QR CODE GENERATOR', a)
blk = t[a:b]
brep('onclick="requestHubBack()">←</div>', 'onclick="requestHubBack()">' + CHEV_L + '</div>')
brep('<div class="page-title">📦 Requests</div>', '<div class="page-title">Requests</div>')
brep('''    <button class="sub-menu-btn req-hub-main" id="req-hub-order-btn" style="display:none" onclick="requestHubGoOrder()">
      <span class="smb-icon">🛒</span>
      <div><div class="smb-label">My Stand Order <span id="req-hub-order-tag" class="req-hub-tag">STOCK · FOOD · IT</span></div><div class="smb-sub">Drinks, snacks, ice → Warehouse · Food → Kitchen · something broken → IT. All in one screen.</div></div>
    </button>''', '''    <div class="sub-menu-btn rq-order" id="req-hub-order-btn" style="display:none">
      <button type="button" class="rq-o-top" onclick="requestHubGoOrder()"><span class="rq-o-ic">''' + I['cart'] + '''</span><span style="flex:1;min-width:0"><span class="rq-o-t">My Stand Order<span id="req-hub-order-tag" class="req-hub-tag">STOCK · FOOD · IT</span></span><span class="rq-o-s" style="display:block">Stock, Food and IT in one screen</span></span>''' + CHEV_R + '''</button>
      <div class="rq-tiles">
        <button type="button" class="rq-tile" onclick="rqGoOrderSec('wh')"><b>Stock</b><span>Drinks, snacks, ice → Warehouse</span></button>
        <button type="button" class="rq-tile" onclick="rqGoOrderSec('food')"><b>Food</b><span>Hot food → Kitchen</span></button>
        <button type="button" class="rq-tile" onclick="rqGoOrderSec('it')"><b>IT / Fix</b><span>Something broken → IT</span></button>
      </div>
    </div>
    <div id="rq-open"></div>''')
# move the order card above the "existing requests" row (mockup order: order card first)
ex_start = blk.index('    <button class="sub-menu-btn" id="req-hub-existing-btn"'); ex_end = blk.index('</button>', ex_start) + len('</button>\n')
ex = blk[ex_start:ex_end]; blk = blk[:ex_start] + blk[ex_end:]
k = blk.index('    <div id="rq-open"></div>') + len('    <div id="rq-open"></div>\n'); blk = blk[:k] + ex + blk[k:]
for emo, key in [('📣', 'list'), ('📦', 'box'), ('🔧', 'wrench'), ('🤝', 'give'), ('📥', 'inbox'), ('💵', 'refund'), ('➕', 'plus'), ('🧾', 'receipt'), ('🔨', 'tool')]:
    brep('<span class="smb-icon">' + emo + '</span>', '<span class="smb-icon">' + I[key] + '</span>')
brep('<span class="smb-icon">⚡</span>', '<span class="smb-icon">' + I['bolt'] + '</span>', 2)
blk = blk.replace('<span class="smb-icon">' + I['bolt'] + '</span>\n      <div><div class="smb-label">Give restock access', '<span class="smb-icon">' + I['key'] + '</span>\n      <div><div class="smb-label">Give restock access', 1)
brep('<summary><span>••• More request tools</span>', '<summary><span>More request tools</span>')
brep('<div class="request-primary-note">Supervisor tools · the old single forms</div>', '<div class="request-primary-note">Supervisor tools · order for any stand</div>')
t = t[:a] + blk + t[b:]

# Requests: header shows just the stand; TEST MODE tag only when on; live "Open now" card
rep("if(sub)sub.textContent=(stand?stand+' · ':'')+requestHubRoleLabel()+' help';",
    "if(sub)sub.textContent=stand||requestHubRoleLabel();\n  { const tg=document.getElementById('req-hub-order-tag'); if(tg)tg.classList.toggle('on',orderTestMode()); }\n  rqRenderOpen(stand,leadership,standLeader);")
JS = r'''
// ── fix-178: Requests menu = mockup (order card shortcuts + live "Open now") ──
async function rqGoOrderSec(sec) {
  requestHubMarkReturn(); await goOrder();
  setTimeout(() => { const el = document.querySelector('#screen-order .ord-sec-' + sec); if (el && el.offsetParent) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 250);
}
function rqAgo(ts) { const m = Math.max(0, Math.round((Date.now() - new Date(ts || Date.now()).getTime()) / 60000)); return m < 1 ? 'just now' : m < 60 ? m + ' min ago' : Math.floor(m / 60) + ' h ' + (m % 60) + ' min ago'; }
function rqItemHtml(x) {
  const k = x.kind, r = x.r, type = k === 'stock' ? 'Stock' : k === 'kitchen' ? 'Food' : 'IT';
  const st = String(r.status || ''); const way = st === 'On the way' || st === 'on_the_way';
  const made = k === 'kitchen' && (st === 'preparing' || st === 'ready');
  const pill = way ? 'On the way' : made ? (st === 'ready' ? 'Ready' : 'Being made') : 'Waiting';
  const mid = k === 'kitchen' ? (way ? 'On the way' : 'Being made') : 'On the way';
  const stepN = way || made ? 2 : 1;
  const sj = k === 'stock' && r.itemsJson && Array.isArray(r.itemsJson.items) ? r.itemsJson.items : null;
  const what = k === 'stock' ? (sj && sj.length ? sj.map(it => escapeHtml(it.itemName) + ' ×' + escapeHtml(it.qty) + (it.unit ? ' ' + escapeHtml(it.unit) : '')).join(', ') + (r.itemsJson.other ? ', ' + escapeHtml(r.itemsJson.other) : '') : escapeHtml(r.items || 'Stock'))
    : k === 'kitchen' ? kitchenItemsText(r) : escapeHtml((r.category || 'IT issue') + (r.subCategory ? ' · ' + r.subCategory : ''));
  const who = k === 'stock' ? (r.claimedBy || '') : k === 'kitchen' ? (r.assigned_runner_name || '') : (r.claimedBy || '');
  const mins = Math.round((Date.now() - new Date(x.t || Date.now()).getTime()) / 60000), late = stepN === 1 && mins >= 15;
  const steps = ['Sent', mid, k === 'it' ? 'Fixed' : 'Delivered'];
  return '<button type="button" class="rq-item" onclick="requestHubOpenExisting()"><div class="rq-row"><span class="rq-tag k-' + k + '">' + type + '</span><span class="rq-pill' + (way || made ? ' way' : '') + '">' + pill + '</span></div>' +
    '<div class="rq-what">' + what + '</div><div class="rq-steps">' + steps.map((s, i) => '<div><i class="' + (i < stepN ? 'on' : '') + '"></i><span class="' + (i < stepN ? 'on' : '') + '">' + s + '</span></div>').join('') + '</div>' +
    '<div class="rq-foot' + (late ? ' late' : '') + '">' + (who ? escapeHtml(ckFirst(who)) + ' · ' : '') + 'Sent ' + rqAgo(x.t) + '</div></button>';
}
async function rqRenderOpen(stand, leadership, standLeader) {
  const box = document.getElementById('rq-open'); if (!box) return;
  const seq = (state._rqSeq || 0) + 1; state._rqSeq = seq;
  if (leadership || !standLeader || !stand) { box.innerHTML = ''; return; }
  box.innerHTML = '<div class="rq-card"><div class="rq-h"><b>Open now</b><span>Loading…</span></div></div>';
  const [stockRes, kitchenRows, itRes] = await Promise.all([
    api('getMyRequests', { stand }).catch(() => ({ requests: [] })),
    kitchenFetchRequests().catch(() => []),
    api('getMyITIssues', { stand }).catch(() => ({ issues: [] }))]);
  if (seq !== state._rqSeq || state.currentScreen !== 'screen-submenu-requests') return;
  const stocks = stockRes.requests || [], kitchens = (kitchenRows || []).filter(r => r.stand === stand), issues = itRes.issues || [];
  const open = [...stocks.filter(r => r.status === 'Pending' || r.status === 'On the way').map(r => ({ kind: 'stock', r, t: r.timestamp })),
    ...kitchens.filter(r => !['delivered', 'cancelled'].includes(r.status)).map(r => ({ kind: 'kitchen', r, t: r.created_at })),
    ...issues.filter(r => r.status === 'Pending' || r.status === 'On the way').map(r => ({ kind: 'it', r, t: r.timestamp }))]
    .sort((a, b) => new Date(a.t || 0) - new Date(b.t || 0));
  const dS = stocks.filter(r => r.status === 'Fulfilled').length, dK = kitchens.filter(r => r.status === 'delivered').length, dI = issues.filter(r => r.status === 'Resolved').length;
  let h = '<div class="rq-card"><div class="rq-h"><b>Open now</b><span>' + (open.length ? open.length + ' waiting on others' : 'Nothing open') + '</span></div>';
  h += open.length ? open.slice(0, 2).map(rqItemHtml).join('') : '<div class="rq-empty">No open Stock, Food or IT requests for this stand.</div>';
  if (open.length > 2) h += '<button type="button" class="rq-more" onclick="requestHubOpenExisting()">Show ' + (open.length - 2) + ' more open</button>';
  h += '</div>';
  const doneBits = [dS ? dS + ' stock delivered' : '', dK ? dK + ' food delivered' : '', dI ? dI + ' IT fixed' : ''].filter(Boolean);
  if (doneBits.length) h += '<button type="button" class="rq-done" onclick="requestHubOpenExisting()"><span class="rq-d-ic">''' + OK.replace('"', '\\"') + r'''</span><span style="flex:1"><b>Done today</b><small>' + doneBits.join(' · ') + '</small></span></button>';
  box.innerHTML = h;
}
'''
JS = JS.replace("'''", "")
rep("function requestHubBack(){", JS + "\nfunction requestHubBack(){")

t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-17\d'", "BUILD_TAG = '2026-11-28-fix-178'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
