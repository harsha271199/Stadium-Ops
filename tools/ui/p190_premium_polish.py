"""fix-190: Premium closer to the mockups (look only — same functions, same saves).
- Check-in rows: check / cross / ⋯. Move and Rate live in the ⋯ menu (same actions as before).
  Rated people get a small "Rated good / needs work" tag. Shift times no longer cut off.
- Location groups: pin icon, mini progress bar, chevron.
- Bottle Tracker tabs: one clean card per tab with a title, short help and numbered steps
  (Tag: 1 Location · 2 Bottle · 3 Scan). Under the scan tile: Read number + type-the-number box
  side by side, Save next to the box, roll colour chips kept (still needed for last-3-digit typing).
  "Saved on this phone · All sent" card at the bottom when nothing is waiting; waiting / failed
  scans still show at the top exactly as before.
- Employee: "Checked in <time>" chip and real role from today's Premium schedule; teammates show
  their real role. Sellers get a brown "Sell a bottle" card on the home screen."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=20: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
esc = lambda s: s.replace("'", "\\'")
I_PIN = esc(SV('<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', 18))
I_CAM = esc(SV('<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>', 18))
I_MOVE = esc(SV('<path d="M7 7h11l-3-3M17 17H6l3 3"/>', 18))
I_STAR = esc(SV('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>', 18))

CSS = r'''
  /* fix-190: Premium polish */
  #prem-checkin-list .prem-row{display:flex;align-items:center}
  #prem-checkin-list .prem-row-info{flex:1;min-width:0}
  #prem-checkin-list .prem-row-meta{white-space:normal!important;overflow:visible!important;text-overflow:clip!important;line-height:1.3}
  #prem-checkin-list .prem-row-actions{display:flex;gap:8px;flex-shrink:0}
  #prem-checkin-list .pm-more-btn{font-size:20px!important;letter-spacing:1px;color:var(--text)}
  .pm-more{display:none;gap:8px;padding:0 0 10px;flex-wrap:wrap}
  .pm-more.open{display:flex}
  .pm-more button{display:flex;align-items:center;gap:8px;flex:1 1 160px;min-height:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);font-weight:800;font-size:14px;font-family:inherit;padding:0 12px;cursor:pointer}
  .pm-fbtag{display:inline-block;margin-left:6px;font-size:11px;font-weight:800;border-radius:999px;padding:1px 8px;vertical-align:2px;background:#E8F5EC;color:#166534}
  .pm-fbtag.bad{background:#FBE7EA;color:#9B0E24}
  #prem-checkin-list .prem-loc-head .pm-pin{flex:none!important;width:34px;height:34px;min-width:34px;border-radius:10px;background:rgba(107,78,22,.12);color:var(--pm-br);display:flex;align-items:center;justify-content:center}
  #prem-checkin-list .prem-loc-head .pm-gname{flex:1;min-width:0}
  #prem-checkin-list .prem-loc-head .pm-gname b{display:block;font-size:16px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  #prem-checkin-list .pm-gbar{display:block;height:5px;border-radius:999px;background:rgba(107,78,22,.15);margin-top:6px;max-width:150px;overflow:hidden}
  #prem-checkin-list .pm-gbar i{display:block;height:100%;background:#16A34A;border-radius:999px}
  /* Bottle Tracker cards */
  html body #bt-overlay .bt-wrap{display:flex;flex-direction:column}
  html body #bt-overlay #bt-outbox.ok{order:9}
  html body #bt-overlay .bt-h2{font-size:18px;font-weight:800;margin:0 0 4px}
  html body #bt-overlay .bt-help{font-size:14px;color:var(--text-2);line-height:1.45;margin:0 0 12px}
  html body #bt-overlay .bt-steps{counter-reset:bts}
  html body #bt-overlay .bt-panel > .form-label{text-transform:none;letter-spacing:0;font-size:14px;font-weight:800;color:var(--text);margin:12px 0 6px}
  html body #bt-overlay .bt-steps > .form-label::before{counter-increment:bts;content:counter(bts) " · "}
  html body #bt-overlay .bt-or{margin-top:10px;padding-top:0;border-top:0}
  html body #bt-overlay .bt-typerow{display:grid;grid-template-columns:auto 1fr;gap:8px}
  html body #bt-overlay .bt-readbtn{display:flex;align-items:center;justify-content:center;gap:6px;margin:0;width:auto;min-height:52px;padding:0 12px;border-radius:14px;border:1.5px solid #F9A8D4;background:var(--bg-card);color:var(--text);font-size:14px;font-weight:800;white-space:nowrap}
  html body #bt-overlay .bt-typebox{display:flex;align-items:center;border:1px solid var(--border-strong);border-radius:14px;background:var(--bg-card);overflow:hidden;min-height:52px}
  html body #bt-overlay .bt-typebox input{flex:1;min-width:0;border:0!important;margin:0!important;background:transparent;font-size:16px;font-weight:700;padding:0 12px;min-height:50px;box-shadow:none!important;border-radius:0}
  html body #bt-overlay .bt-typebox button{margin:0 4px 0 0;width:auto;min-height:42px;padding:0 14px;border-radius:10px;font-weight:800;font-size:14px}
  html body #bt-overlay .bt-roll{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin:10px 0 0;font-size:13px;font-weight:700;color:var(--text-2)}
  html body #bt-overlay .bt-roll:empty{display:none}
  html body #bt-overlay .bt-hint{font-size:13px;color:var(--text-2);line-height:1.4;margin:8px 0 0}
  html body #bt-overlay .bt-sync{display:flex;align-items:flex-start;justify-content:space-between;gap:10px;background:var(--bg-card);border:1px solid var(--border);border-radius:18px;padding:14px 16px;margin:4px 0 16px}
  html body #bt-overlay .bt-sync b{display:block;font-size:15px;font-weight:800}
  html body #bt-overlay .bt-sync small{display:block;font-size:13px;color:var(--text-2);margin-top:2px;line-height:1.35}
  html body #bt-overlay .bt-sync-ok{flex-shrink:0;font-size:12px;font-weight:800;border-radius:999px;padding:3px 10px;background:#E8F5EC;color:#166534}
  /* employee + seller home */
  .pm-loc .pm-loc-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
  .pm-in{font-size:12px;font-weight:800;border-radius:999px;padding:3px 10px;background:#E8F5EC;color:#166534;white-space:nowrap}
  .pm-in.no{background:var(--bg-elevated);color:var(--text-2)}
  #prem-bottles-btn.pm-sell{background:#6B4E16!important;border-color:#6B4E16!important;color:#fff}
  #prem-bottles-btn.pm-sell .pm-bt-ic{background:rgba(255,255,255,.16);color:#fff}
  #prem-bottles-btn.pm-sell .pm-bt-s,#prem-bottles-btn.pm-sell .pm-bt-chev{color:rgba(255,255,255,.85)}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# ---- check-in rows: ✓ ✕ ⋯ ----
rep("""          '<div class="prem-row-name">' + escapeHtml(r.worker_name) + (r.is_walkin ?""",
    """          '<div class="prem-row-name">' + escapeHtml(r.worker_name) + (_premFbDone[r.id] ? '<span class="pm-fbtag' + (_premFbDone[r.id] === 'good' ? '' : ' bad') + '">' + (_premFbDone[r.id] === 'good' ? 'Rated good' : 'Needs work') + '</span>' : '') + (r.is_walkin ?""")
rep("""          '<button class="prem-move-btn" onclick="premiumToggleMoveRow(' + r.id + ')" aria-label="Move">↔</button>' +
          '<button class="prem-move-btn' + (_premFbDone[r.id] ? ' fb-done' : '') + '" onclick="premiumToggleFb(' + r.id + ')" aria-label="Feedback">' + (_premFbDone[r.id] === 'good' ? '👍' : _premFbDone[r.id] ? '👎' : '⭐') + '</button>' +
        '</div>' +
      '</div>' +""", """          '<button class="prem-move-btn pm-more-btn" onclick="pmRowMore(' + r.id + ')" aria-label="More: move or rate">⋯</button>' +
        '</div>' +
      '</div>' +
      '<div class="pm-more" id="pm-more-' + r.id + '"><button onclick="pmRowMore(' + r.id + ');premiumToggleMoveRow(' + r.id + ')">""" + I_MOVE + """Move to another location</button><button onclick="pmRowMore(' + r.id + ');premiumToggleFb(' + r.id + ')">""" + I_STAR + """' + (_premFbDone[r.id] ? 'Rated · change' : 'Rate this shift') + '</button></div>' +""")
rep("""        '<span>' + escapeHtml(loc) + '</span>' +
        '<span class="prem-loc-count' + (presentCount === all.length ? ' done' : '') + '">' + presentCount + '/' + all.length + '</span>' +""",
    """        '<span class="pm-pin">""" + I_PIN + """</span><span class="pm-gname"><b>' + escapeHtml(loc) + '</b><span class="pm-gbar"><i style="width:' + (all.length ? Math.round(presentCount / all.length * 100) : 0) + '%"></i></span></span>' +
        '<span class="prem-loc-count' + (presentCount === all.length ? ' done' : '') + '">' + presentCount + '/' + all.length + '</span>' +""")

# ---- Bottle Tracker tab cards ----
rep("""  body.innerHTML = '<div class="notice info">1) Pick where the bottles go and which bottle. 2) Stick the labels on. 3) Scan them one after another — each beep is saved.</div>' +
    '<div class="bt-panel"><label class="form-label" style="margin-top:0">Location</label>""",
    """  body.innerHTML = '<div class="bt-panel bt-steps"><div class="bt-h2">Tag new bottles</div><div class="bt-help">Pick where and which bottle once, then scan every label in a row. Each beep is saved.</div><label class="form-label">Location</label>""")
rep("""    btBottlePicker() +
    btNumberBox('btSaveTag', 'Save') + '</div>' +""", """    btBottlePicker() +
    '<label class="form-label">Stick the labels on, then scan one after another</label>' +
    btNumberBox('btSaveTag', 'Save') + '</div>' +""")
rep("""  document.getElementById('bt-body').innerHTML = '<div class="notice info">Moving bottles? Pick where they are going, then scan each sticker. Every move is kept in the bottle\\'s history.</div>' +
    '<div class="bt-panel"><label class="form-label" style="margin-top:0">Move to</label>""",
    """  document.getElementById('bt-body').innerHTML = '<div class="bt-panel bt-steps"><div class="bt-h2">Move bottles</div><div class="bt-help">Pick where they are going, then scan each sticker. Every move is kept in the bottle\\'s history.</div><label class="form-label">Move to</label>""")
rep("""    btNumberBox('btMoveBottle', 'Move') + '</div><div id="bt-session"></div>';""",
    """    '<label class="form-label">Scan each bottle</label>' + btNumberBox('btMoveBottle', 'Move') + '</div><div id="bt-session"></div>';""")
rep("""    '<div class="notice info">Guest bought a whole bottle? Pick where it was sold, then scan the bottle\\'s sticker. It is recorded as SOLD (not empty).</div>' +
    '<div class="bt-panel"><label class="form-label" style="margin-top:0">Sold at</label>""",
    """    '<div class="bt-panel bt-steps"><div class="bt-h2">Sell a bottle</div><div class="bt-help">Guest bought a whole bottle? Pick where it was sold, then scan it. It is saved as sold, not empty.</div><label class="form-label">Sold at</label>""")
rep("""    btNumberBox('btMarkSold', 'Sold') + '</div><div id="bt-session"></div>';""",
    """    '<label class="form-label">Scan the bottle</label>' + btNumberBox('btMarkSold', 'Sold') + '</div><div id="bt-session"></div>';""")
rep("""  document.getElementById('bt-body').innerHTML = '<div class="notice info">Empty bottles came back? Scan each sticker, then peel it off. Each beep is saved.</div>' + '<div class="bt-panel">' + btNumberBox('btMarkEmpty', 'Empty') + '</div><div id="bt-session"></div>';""",
    """  document.getElementById('bt-body').innerHTML = '<div class="bt-panel"><div class="bt-h2">Empty bottles</div><div class="bt-help">Empty bottles came back? Scan each sticker, then peel it off. Each beep is saved.</div>' + btNumberBox('btMarkEmpty', 'Empty') + '</div><div id="bt-session"></div>';""")

# number box: scan tile, then [Read number | type box + action], roll chips, hint. Same ids / onclicks.
a = t.index('function btNumberBox(action, label) {'); b = t.index("<div id=\"bt-msg\" style=\"margin-top:10px\"></div>';\n}", a)
fn = t[a:b]
r0 = fn.index("  return '<div class=\"bt-scanrow\"")
for must in ["btScan(\\'' + action + '\\')", "btReadNumber(\\'' + action + '\\')", 'id="bt-no"', "' + action + '()", "<div id=\"bt-rollchips\">' + chips + '</div>"]:
    if must not in fn: raise SystemExit('numberbox missing ' + must)
scan_btn = fn[fn.index("<button class=\"btn btn-primary bt-scanbtn\""):fn.index("</button>' +", fn.index('bt-scanbtn')) + len('</button>')]
new_ret = ("  return '<div class=\"bt-scanrow\" style=\"display:flex;gap:6px;margin:6px 0 10px\">" + scan_btn + "</div>' +\n"
  "    '<div class=\"bt-or\"><div class=\"bt-typerow\"><button class=\"btn bt-readbtn\" onclick=\"btReadNumber(\\'' + action + '\\')\">" + I_CAM + "Read number</button>' +\n"
  "    '<div class=\"bt-typebox\"><input class=\"form-input\" id=\"bt-no\" inputmode=\"numeric\" autocomplete=\"off\" placeholder=\"Type number\" onkeydown=\"if(event.key===\\'Enter\\')' + action + '()\">' +\n"
  "    '<button class=\"btn btn-primary\" onclick=\"' + action + '()\">' + label + '</button></div></div>' +\n"
  "    '<div id=\"bt-rollchips\" class=\"bt-roll\">' + chips + '</div>' +\n"
  "    '<div class=\"bt-hint\">No Dymo label yet? \\u201cRead number\\u201d reads the sticker with the camera. Typing? The last 3 digits is enough' + (chips ? ' \\u2014 pick the roll' : '') + '.</div></div>' +\n"
  "    '<div id=\"bt-pick\" style=\"margin-top:6px\"></div>")
t = t[:a] + fn[:r0] + new_ret + t[b:]
# roll chips: keep their own buttons/colours, drop only the wrapper's inline layout so .bt-roll lays them out
rep("""const chips = cols.length > 1 ? '<div style="display:flex;gap:6px;align-items:center;margin:4px 0 6px;font-size:12px;flex-wrap:wrap">Roll: ' + cols.concat(['Any'])""",
    """const chips = cols.length > 1 ? '<span>Roll:</span>' + cols.concat(['Any'])""")
m = re.search(r"\.join\(''\) \+ '</div>' : '';\n  return '<div class=\"bt-scanrow\"", t)
if not m: raise SystemExit('chips tail')
t = t[:m.start()] + ".join('') : '';\n  return '<div class=\"bt-scanrow\"" + t[m.end():]

# outbox: show "All sent" card (at the bottom) when nothing is waiting
rep("""  const q = btOutbox(), wait = q.filter(o => !o.failed), bad = q.filter(o => o.failed);
  if (!q.length) { el.innerHTML = ''; return; }""", """  const q = btOutbox(), wait = q.filter(o => !o.failed), bad = q.filter(o => o.failed);
  el.classList.toggle('ok', !q.length);
  if (!q.length) { el.innerHTML = '<div class="bt-sync"><div><b>Saved on this phone</b><small>If the signal drops, scans wait here and send by themselves.</small></div><span class="bt-sync-ok">All sent</span></div>'; return; }""")

# ---- employee home: checked-in chip, real roles; seller card ----
rep("""  const locCard = '<div class="pm-loc"><small>Your location' + (myLocations.length === 1 ? '' : 's') + ' today</small><b>' + escapeHtml(myLocations.length ? myLocations.join(', ') : 'Not assigned yet') + '</b><span>' + escapeHtml(myLocations.length ? premiumRoleLabel(state.staffAccount && state.staffAccount.role) : 'Ask your Premium Manager to assign you.') + '</span></div>';""",
    """  const today = await pmTodayRows();
  const meRow = today.find(x => String(x.employee_id) === String(myId));
  const inChip = meRow ? (meRow.status === 'present' ? '<span class="pm-in">Checked in' + (meRow.checked_in_at ? ' ' + new Date(meRow.checked_in_at).toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' }) : '') + '</span>' : '<span class="pm-in no">Not checked in yet</span>') : '';
  const roleOf = (id, fallbackRole) => { const s = today.find(x => String(x.employee_id) === String(id)); return s && s.role_title ? s.role_title : premiumRoleLabel(fallbackRole); };
  const myLine = meRow ? [meRow.role_title, meRow.start_time ? meRow.start_time + '–' + (meRow.end_time || '') : ''].filter(Boolean).join(' · ') : premiumRoleLabel(state.staffAccount && state.staffAccount.role);
  const locCard = '<div class="pm-loc"><div class="pm-loc-top"><small>Your location' + (myLocations.length === 1 ? '' : 's') + ' today</small>' + inChip + '</div><b>' + escapeHtml(myLocations.length ? myLocations.join(', ') : 'Not assigned yet') + '</b><span>' + escapeHtml(myLocations.length ? myLine : 'Ask your Premium Manager to assign you.') + '</span></div>';""")
rep("""    return '<div class="pm-mate"><span class="pm-av">' + escapeHtml(ini) + '</span><div><b>' + escapeHtml(nm) + '</b><small>' + escapeHtml(premiumRoleLabel(r.role)) + '</small></div></div>';""",
    """    return '<div class="pm-mate"><span class="pm-av">' + escapeHtml(ini) + '</span><div><b>' + escapeHtml(nm) + '</b><small>' + escapeHtml(roleOf(r.employee_id, r.role)) + '</small></div></div>';""")
rep("  document.getElementById('pm-kicker').textContent = role === 'premium_manager' ? 'Premium manager' : 'Premium';\n",
    """  document.getElementById('pm-kicker').textContent = role === 'premium_manager' ? 'Premium manager' : 'Premium';
  const bb = document.getElementById('prem-bottles-btn');
  if (bb && role === 'premium_seller') {
    bb.classList.add('pm-sell');
    const tt = bb.querySelector('.pm-bt-t'), ss = bb.querySelector('.pm-bt-s'), ch = bb.querySelector('.pm-chips');
    if (tt) tt.textContent = 'Sell a bottle'; if (ss) ss.textContent = 'Selling is switched on for you today'; if (ch) ch.innerHTML = '';
  }
""")

JS = r'''
// fix-190: row ⋯ menu + today's Premium schedule for the employee home (read only).
function pmRowMore(id) {
  const el = document.getElementById('pm-more-' + id); if (!el) return;
  const open = !el.classList.contains('open');
  document.querySelectorAll('.pm-more.open').forEach(x => x.classList.remove('open'));
  if (open) el.classList.add('open');
}
async function pmTodayRows() {
  try {
    const rows = await sb('premium_schedule?event_date=eq.' + localISODate() + '&select=employee_id,role_title,location_name,status,checked_in_at,start_time,end_time');
    return Array.isArray(rows) ? rows : [];
  } catch (e) { return []; }
}
'''
k = t.index('function pmHeaderSync(role) {'); t = t[:k] + JS.lstrip('\n') + t[k:]

t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-04-fix-190'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
