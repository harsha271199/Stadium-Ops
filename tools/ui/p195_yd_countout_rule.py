"""fix-195: Yellow Dog download — the manager's rule.

  Count In (already holds anything delivered before Count In)
  + Manual Restock (delivered during the game)  + S to S In − S to S Out − Waste
  Count Out = counted Count Out + anything delivered AFTER Count Out
              (40 cups counted + 40 restocked after = 80 — the stand closes with 80,
               which is also next game's expected)
The separate "Restock (before Count In)" and "After Count Out" columns are gone from the paste;
the CSV keeps two info columns at the end (Counted Out on sheet, Added after Count Out) so a
changed Count Out can be checked. The app's own counts, expected counts and Sold are unchanged."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

# helper: Count Out for Yellow Dog = counted + after-Count-Out restocks (blank stays blank)
rep("function ydPasteCSV() {",
    "// fix-195: Count Out for Yellow Dog = what was counted + anything delivered after Count Out.\n"
    "function ydOut(it) { if (it.countOut === undefined || it.countOut === null || String(it.countOut).trim() === '') return ydNum(it.afterCountOut) ? ydNum(it.afterCountOut) : ''; return Math.round((ydNum(it.countOut) + ydNum(it.afterCountOut)) * 100) / 100; }\n"
    "function ydPasteCSV() {")

# CSV body
pat = re.compile(r"  // fix-191: restocks split by time against the stand's Count In / Count Out\.\n.*?\n  \}\);\n(?=  const a = document\.createElement\('a'\);)", re.S)
new = """  // fix-195: Count In · Manual Restock · S to S · Waste · Count Out (+ restock after Count Out).
  let csv = 'Stand,Yellow Dog Stand,Tab,#,Description,Count In,Manual Restock (during game),S to S Tran In,S to S Tran Out,Waste,Count Out (incl. restock after Count Out),(info) Counted Out on sheet,(info) Added after Count Out\\n';
  const row = it => [ydNum(it.countIn), ydManual(it), ydNum(it.s2sIn), ydNum(it.s2sOut), ydNum(it.waste), ydOut(it), (it.countOut === undefined || it.countOut === '' ? '' : ydNum(it.countOut)), ydNum(it.afterCountOut) || ''];
  data.stands.forEach(s => {
    const g = ydSplit(s), y = g.ydStand || '(app sheet order)';
    g.charge.forEach((it, i) => { csv += [s.stand, y, 'Chargeables', i + 1, it.ydName || it.itemName].concat(row(it)).map(q).join(',') + '\\n'; });
    g.nonch.forEach((it, i) => { csv += [s.stand, y, 'Non-Chargeables & Supplies', i + 1, it.ydName || it.itemName, '', '', '', '', '', ydOut(it), (it.countOut === undefined || it.countOut === '' ? '' : ydNum(it.countOut)), ydNum(it.afterCountOut) || ''].map(q).join(',') + '\\n'; });
    g.extra.forEach(it => { csv += [s.stand, y, 'NOT IN YELLOW DOG LIST - enter by hand', '', it.itemName].concat(row(it)).map(q).join(',') + '\\n'; });
  });
"""
t, k = pat.subn(lambda m: new, t)
if k != 1: raise SystemExit('csv body %d' % k)

# copy-paste screen table + buttons
rep("""  const cRows = g.charge.map((it, i) => '<tr>' + n(i) + nm(it) + '<td style="' + td + ';color:var(--text-2)">' + ydNum(it.preRestock) + '</td><td style="' + td + '">' + ydNum(it.countIn) + '</td><td style="' + td + ';color:#2563EB">' + ydManual(it) + '</td><td style="' + td + '">' + ydNum(it.waste) + '</td><td style="' + td + '">' + ydNum(it.countOut) + '</td><td style="' + td + ';color:var(--text-3)">' + ydNum(it.afterCountOut) + '</td></tr>').join('');""",
    """  const outCell = it => ydNum(it.afterCountOut) ? ydOut(it) + ' <span style="font-size:10px;font-weight:400;color:var(--text-3)">(' + ydNum(it.countOut) + '+' + ydNum(it.afterCountOut) + ')</span>' : ydNum(it.countOut);
  const cRows = g.charge.map((it, i) => '<tr>' + n(i) + nm(it) + '<td style="' + td + '">' + ydNum(it.countIn) + '</td><td style="' + td + ';color:#2563EB">' + ydManual(it) + '</td><td style="' + td + '">' + ydNum(it.waste) + '</td><td style="' + td + '">' + outCell(it) + '</td></tr>').join('');""")
rep("""    '<div style="display:flex;gap:6px;margin:0 0 6px"><button class="btn btn-ghost" style="margin:0;flex:1;font-size:12px" onclick="ydCopy(\\'pre\\')">📋 Copy Restock (before Count In)</button><button class="btn btn-ghost" style="margin:0;flex:1;font-size:12px" onclick="ydCopy(\\'manual\\')">📋 Copy Manual Restock</button></div>' +
    '<div style="font-size:11px;color:var(--text-2);margin:0 0 6px">Restocks are split by time: <b>Restock</b> = delivered before Count In (already in Count In — Yellow Dog\\'s Restock column only). <b>Manual</b> = delivered during the game. <b>After Out</b> = after Count Out, for the next game — not part of this game.</div>' +
    (g.charge.length ? tbl('<th style="' + th + '">Restock</th><th style="' + th + '">Count In</th><th style="' + th + '">Manual</th><th style="' + th + '">Waste</th><th style="' + th + '">Count Out</th><th style="' + th + '">After Out</th>', cRows) : '<div style="font-size:12px;color:var(--text-3)">None</div>') +""",
    """    '<button class="btn btn-ghost" style="margin:0 0 6px;font-size:12px" onclick="ydCopy(\\'manual\\')">📋 Copy Manual Restock</button>' +
    '<div style="font-size:11px;color:var(--text-2);margin:0 0 6px">Delivered before Count In is already in <b>Count In</b>. <b>Manual</b> = delivered during the game. Delivered after Count Out is added to <b>Count Out</b> (shown as counted+added) — the stand closed with that stock.</div>' +
    (g.charge.length ? tbl('<th style="' + th + '">Count In</th><th style="' + th + '">Manual</th><th style="' + th + '">Waste</th><th style="' + th + '">Count Out</th>', cRows) : '<div style="font-size:12px;color:var(--text-3)">None</div>') +""")
rep("""      g.extra.map(it => '<div style="font-size:11px;padding:3px 0;border-bottom:1px solid var(--border)">' + escapeHtml(it.itemName) + ' — ' + (ydNum(it.preRestock) ? 'Restock ' + ydNum(it.preRestock) + ' · ' : '') + 'In ' + ydNum(it.countIn) + (ydManual(it) ? ' · Manual ' + ydManual(it) : '') + ' · Waste ' + ydNum(it.waste) + ' · Out ' + ydNum(it.countOut) + (ydNum(it.afterCountOut) ? ' · After Out ' + ydNum(it.afterCountOut) : '') + '</div>').join('') : '') +""",
    """      g.extra.map(it => '<div style="font-size:11px;padding:3px 0;border-bottom:1px solid var(--border)">' + escapeHtml(it.itemName) + ' — In ' + ydNum(it.countIn) + (ydManual(it) ? ' · Manual ' + ydManual(it) : '') + ' · Waste ' + ydNum(it.waste) + ' · Out ' + ydOut(it) + '</div>').join('') : '') +""")
rep("""    ? g.charge.map(it => [ydNum(it.countIn), ydNum(it.waste), ydNum(it.countOut)].join('\\t')).join('\\n')
    : which === 'pre' ? g.charge.map(it => String(ydNum(it.preRestock))).join('\\n')
    : which === 'manual' ? g.charge.map(it => String(ydManual(it))).join('\\n')
    : g.nonch.map(it => String(ydNum(it.countOut))).join('\\n');""",
    """    ? g.charge.map(it => [ydNum(it.countIn), ydNum(it.waste), ydNum(ydOut(it))].join('\\t')).join('\\n')
    : which === 'manual' ? g.charge.map(it => String(ydManual(it))).join('\\n')
    : g.nonch.map(it => String(ydNum(ydOut(it)))).join('\\n');""")
# non-chargeable table shows the same Count Out
rep("""  const nRows = g.nonch.map((it, i) => '<tr>' + n(i) + nm(it) + '<td style="' + td + '">' + ydNum(it.countOut) + '</td></tr>').join('');""",
    """  const nRows = g.nonch.map((it, i) => '<tr>' + n(i) + nm(it) + '<td style="' + td + '">' + (ydNum(it.afterCountOut) ? ydOut(it) + ' <span style="font-size:10px;font-weight:400;color:var(--text-3)">(' + ydNum(it.countOut) + '+' + ydNum(it.afterCountOut) + ')</span>' : ydNum(it.countOut)) + '</td></tr>').join('');""")

t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-15-fix-195'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
