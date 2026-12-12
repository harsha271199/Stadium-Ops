"""fix-191: Yellow Dog download sorts every restock by WHEN it happened.

Each stock movement (warehouse delivery, Force Restock, its undo, stand-to-stand
transfer) is compared with that stand's own Count In and Count Out times:
  before Count In  -> "Restock (before Count In)"  — already inside Count In, never added again
  between them     -> "Manual Restock" (warehouse/Force) or S to S In/Out (stand transfers)
  after Count Out  -> "After Count Out (next game)" — not part of this game
Undone Force Restocks are now subtracted (they were missing before, so +2, undo, +3 showed 5).
Sold in the app report uses only what moved during the game.
Counting, restocking and expected counts are unchanged — this is the report/download only."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)

# 1. Also read Force Restock undos.
rep("movement_type=in.(transfer_in,force_stock,stand_transfer)&select=*'",
    "movement_type=in.(transfer_in,force_stock,force_stock_undo,stand_transfer)&select=*'", 2)

# 2. Split the ledger by time against each stand's Count In / Count Out.
OLD = """      allLedger.forEach(m => {
        const realStand = standKeys[(m.stand||'').trim().toLowerCase()];
        if (!realStand || !m.item_name) return;
        const it = getItem(realStand, m.item_name);
        // Yellow Dog keeps In-Event Restocks and Stand-to-Stand transfers in separate columns.
        if (m.movement_type === 'stand_transfer') { if (m.direction === 'out') it.s2sOut = num(it.s2sOut) + num(m.qty); else it.s2sIn = num(it.s2sIn) + num(m.qty); }
        else if (m.direction !== 'out') it.restockIn = num(it.restockIn) + num(m.qty);
        if (m.direction === 'out') {
          it._ledgerOutSeen = true;
          it._ledgerOut = num(it._ledgerOut) + num(m.qty);
        } else {
          it._ledgerInSeen = true;
          it._ledgerIn = num(it._ledgerIn) + num(m.qty);
        }
      });
"""
NEW = """      // fix-191: every movement is placed by its time against THIS stand's
      // latest Count In and Count Out (a next-morning Count Out borrowed above
      // counts too). Before Count In = already inside the Count In number;
      // after Count Out = stock for the next game. Only what moved in between
      // belongs to this game. No Count In saved = everything counts as during
      // (same as before). A Count Out older than the Count In is ignored.
      const ydWin = {};
      entries.forEach(e => {
        const k = String(e.stand || '').trim().toLowerCase(), tm = new Date(e.created_at).getTime();
        if (!k || isNaN(tm)) return;
        const w = (ydWin[k] = ydWin[k] || {});
        if (e.phase === 'Count In') w.ci = Math.max(w.ci || 0, tm);
        else if (e.phase === 'Count Out') w.co = Math.max(w.co || 0, tm);
      });
      const ydPhase = (stand, ts) => {
        const w = ydWin[String(stand || '').trim().toLowerCase()] || {}, tm = new Date(ts).getTime();
        if (!w.ci || isNaN(tm)) return 'during';
        if (tm < w.ci) return 'pre';
        if (w.co && w.co > w.ci && tm > w.co) return 'after';
        return 'during';
      };
      // An undo belongs where the restock it removes was: the latest matching
      // Force Restock (same delivery + item) at or before the undo.
      const ydOrig = {};
      allLedger.forEach(m => {
        if (m.movement_type !== 'force_stock') return;
        const k = String(m.ref_table || '') + '|' + String(m.ref_id || '') + '|' + ydItemKey(m.item_name);
        (ydOrig[k] = ydOrig[k] || []).push(m.ts);
      });
      const ydUndoTs = m => {
        const tu = new Date(m.ts).getTime();
        const c = (ydOrig[String(m.ref_table || '') + '|' + String(m.ref_id || '') + '|' + ydItemKey(m.item_name)] || [])
          .filter(x => new Date(x).getTime() <= tu).sort((a, b) => new Date(b) - new Date(a));
        return c[0] || m.ts;
      };
      allLedger.forEach(m => {
        const realStand = standKeys[(m.stand||'').trim().toLowerCase()];
        if (!realStand || !m.item_name) return;
        const it = getItem(realStand, m.item_name);
        const isUndo = m.movement_type === 'force_stock_undo';
        const isS2S = m.movement_type === 'stand_transfer';
        const ph = ydPhase(realStand, isUndo ? ydUndoTs(m) : m.ts);
        const q = num(m.qty), sq = m.direction === 'out' ? -q : q;
        if (it.restockIn === undefined) it.restockIn = 0;
        if (ph === 'pre') it.preRestock = num(it.preRestock) + sq;
        else if (ph === 'after') it.afterCountOut = num(it.afterCountOut) + sq;
        // Yellow Dog keeps In-Event (manual) restocks and Stand-to-Stand transfers in separate columns.
        else if (isS2S) { if (m.direction === 'out') it.s2sOut = num(it.s2sOut) + q; else it.s2sIn = num(it.s2sIn) + q; }
        else it.restockIn = num(it.restockIn) + sq;
        // Sold math: only movement during the game (Count In / Count Out already hold the rest).
        if (isS2S && m.direction === 'out') {
          it._ledgerOutSeen = true;
          it._ledgerOut = num(it._ledgerOut) + (ph === 'during' ? q : 0);
        } else {
          it._ledgerInSeen = true;
          it._ledgerIn = num(it._ledgerIn) + (ph === 'during' ? sq : 0);
        }
      });
"""
rep(OLD, NEW)

# 3. Shared helper for the manual (during-game) restock number.
rep("function ydPasteCSV() {",
    "// fix-191: during-game warehouse/Force restocks (ledger), else the stand's own Transfer form.\n"
    "function ydManual(it) { return it.restockIn !== undefined ? ydNum(it.restockIn) : (it.s2sIn === undefined && it.transferIn !== undefined && it.transferIn !== '' ? ydNum(it.transferIn) : 0); }\n"
    "function ydPasteCSV() {")
rep("""  let csv = 'Stand,Yellow Dog Stand,Tab,#,Description,Count In,In-Event Restocks,S to S Tran In,S to S Tran Out,Waste,Count Out\\n';
  // Restocks: warehouse deliveries from the ledger, else the stand's own Transfer form.
  const rs = it => it.restockIn !== undefined ? ydNum(it.restockIn) : (it.s2sIn === undefined && it.transferIn !== undefined && it.transferIn !== '' ? ydNum(it.transferIn) : 0);
  const mv = it => [rs(it), ydNum(it.s2sIn), ydNum(it.s2sOut)];
""", """  // fix-191: restocks split by time against the stand's Count In / Count Out.
  let csv = 'Stand,Yellow Dog Stand,Tab,#,Description,Restock (before Count In - already in Count In),Count In,Manual Restock (during game),S to S Tran In,S to S Tran Out,Waste,Count Out,After Count Out (next game - not this game)\\n';
  const row = it => [ydNum(it.preRestock), ydNum(it.countIn), ydManual(it), ydNum(it.s2sIn), ydNum(it.s2sOut), ydNum(it.waste), ydNum(it.countOut), ydNum(it.afterCountOut)];
""")
n0 = len(t)
t, k1 = re.subn(r", ydNum\(it\.countIn\)\]\.concat\(mv\(it\), \[ydNum\(it\.waste\), ydNum\(it\.countOut\)\]\)", "].concat(row(it))", t)
if k1 != 2: raise SystemExit('csv rows %d' % k1)
t, k2 = re.subn(r"'Non-Chargeables & Supplies', i \+ 1, ([^,\]]+(?: \|\| it\.itemName)?), '', '', '', '', '', ydNum\(it\.countOut\)\]", r"'Non-Chargeables & Supplies', i + 1, \1, '', '', '', '', '', '', ydNum(it.countOut), '']", t)
if k2 != 1: raise SystemExit('nonch row %d' % k2)

# 4. Copy-paste screen: show the split and let each restock column be copied on its own.
rep("""  const cRows = g.charge.map((it, i) => '<tr>' + n(i) + nm(it) + '<td style="' + td + '">' + ydNum(it.countIn) + '</td><td style="' + td + '">' + ydNum(it.waste) + '</td><td style="' + td + '">' + ydNum(it.countOut) + '</td></tr>').join('');""",
    """  const cRows = g.charge.map((it, i) => '<tr>' + n(i) + nm(it) + '<td style="' + td + ';color:var(--text-2)">' + ydNum(it.preRestock) + '</td><td style="' + td + '">' + ydNum(it.countIn) + '</td><td style="' + td + ';color:#2563EB">' + ydManual(it) + '</td><td style="' + td + '">' + ydNum(it.waste) + '</td><td style="' + td + '">' + ydNum(it.countOut) + '</td><td style="' + td + ';color:var(--text-3)">' + ydNum(it.afterCountOut) + '</td></tr>').join('');""")
rep("""    '<button class="btn btn-primary" style="margin:6px 0" onclick="ydCopy(\\'charge\\')">📋 Copy Count In · Waste · Count Out</button>' +
    (g.charge.length ? tbl('<th style="' + th + '">Count In</th><th style="' + th + '">Waste</th><th style="' + th + '">Count Out</th>', cRows) : '<div style="font-size:12px;color:var(--text-3)">None</div>') +""",
    """    '<button class="btn btn-primary" style="margin:6px 0" onclick="ydCopy(\\'charge\\')">📋 Copy Count In · Waste · Count Out</button>' +
    '<div style="display:flex;gap:6px;margin:0 0 6px"><button class="btn btn-ghost" style="margin:0;flex:1;font-size:12px" onclick="ydCopy(\\'pre\\')">📋 Copy Restock (before Count In)</button><button class="btn btn-ghost" style="margin:0;flex:1;font-size:12px" onclick="ydCopy(\\'manual\\')">📋 Copy Manual Restock</button></div>' +
    '<div style="font-size:11px;color:var(--text-2);margin:0 0 6px">Restocks are split by time: <b>Restock</b> = delivered before Count In (already in Count In — Yellow Dog\\'s Restock column only). <b>Manual</b> = delivered during the game. <b>After Out</b> = after Count Out, for the next game — not part of this game.</div>' +
    (g.charge.length ? tbl('<th style="' + th + '">Restock</th><th style="' + th + '">Count In</th><th style="' + th + '">Manual</th><th style="' + th + '">Waste</th><th style="' + th + '">Count Out</th><th style="' + th + '">After Out</th>', cRows) : '<div style="font-size:12px;color:var(--text-3)">None</div>') +""")
rep("""      g.extra.map(it => '<div style="font-size:11px;padding:3px 0;border-bottom:1px solid var(--border)">' + escapeHtml(it.itemName) + ' — In ' + ydNum(it.countIn) + ' · Waste ' + ydNum(it.waste) + ' · Out ' + ydNum(it.countOut) + '</div>').join('') : '') +""",
    """      g.extra.map(it => '<div style="font-size:11px;padding:3px 0;border-bottom:1px solid var(--border)">' + escapeHtml(it.itemName) + ' — ' + (ydNum(it.preRestock) ? 'Restock ' + ydNum(it.preRestock) + ' · ' : '') + 'In ' + ydNum(it.countIn) + (ydManual(it) ? ' · Manual ' + ydManual(it) : '') + ' · Waste ' + ydNum(it.waste) + ' · Out ' + ydNum(it.countOut) + (ydNum(it.afterCountOut) ? ' · After Out ' + ydNum(it.afterCountOut) : '') + '</div>').join('') : '') +""")
rep("""  const txt = which === 'charge'
    ? g.charge.map(it => [ydNum(it.countIn), ydNum(it.waste), ydNum(it.countOut)].join('\\t')).join('\\n')
    : g.nonch.map(it => String(ydNum(it.countOut))).join('\\n');
  const n = which === 'charge' ? g.charge.length : g.nonch.length;""",
    """  const txt = which === 'charge'
    ? g.charge.map(it => [ydNum(it.countIn), ydNum(it.waste), ydNum(it.countOut)].join('\\t')).join('\\n')
    : which === 'pre' ? g.charge.map(it => String(ydNum(it.preRestock))).join('\\n')
    : which === 'manual' ? g.charge.map(it => String(ydManual(it))).join('\\n')
    : g.nonch.map(it => String(ydNum(it.countOut))).join('\\n');
  const n = which === 'nonch' ? g.nonch.length : g.charge.length;""")

# 5. Inventory CSV + on-screen table: show the before / after columns.
rep("  let csv = 'Stand,Item,Unit,Pack,Exp Start,Count In,Transfer In,Delivered (Stock Req),Transfer Gap,Transfer Out,Waste,Count Out,Sold,Variance\\n';",
    "  let csv = 'Stand,Item,Unit,Pack,Exp Start,Restock before Count In (already in Count In),Count In,Transfer In (during game),Delivered (Stock Req),Transfer Gap,Transfer Out (during game),Waste,Count Out,After Count Out (next game),Sold,Variance\\n';")
rep("      const row = [s.stand, it.itemName, it.unit, it.pack, it.expStart, it.countIn, it.transferIn, (it.delivered || ''), (it.transferGap || ''), it.transferOut, it.waste, it.countOut, (it.sold !== undefined ? it.sold : ''), (it.variance !== undefined ? it.variance : '')];",
    "      const row = [s.stand, it.itemName, it.unit, it.pack, it.expStart, (it.preRestock || ''), it.countIn, it.transferIn, (it.delivered || ''), (it.transferGap || ''), it.transferOut, it.waste, it.countOut, (it.afterCountOut || ''), (it.sold !== undefined ? it.sold : ''), (it.variance !== undefined ? it.variance : '')];")
rep("""    html += '<th style="padding:6px;font-weight:600;text-align:right">Count In</th>';
    html += '<th style="padding:6px;font-weight:600;text-align:right">+In</th>';""",
    """    html += '<th style="padding:6px;font-weight:600;text-align:right" title="Delivered before Count In — already inside Count In">Pre-game</th>';
    html += '<th style="padding:6px;font-weight:600;text-align:right">Count In</th>';
    html += '<th style="padding:6px;font-weight:600;text-align:right">+In</th>';""")
rep("""    html += '<th style="padding:6px;font-weight:600;text-align:right">Count Out</th>';
    html += '<th style="padding:6px;font-weight:600;text-align:right;color:var(--aramark-red)">Sold</th>';""",
    """    html += '<th style="padding:6px;font-weight:600;text-align:right">Count Out</th>';
    html += '<th style="padding:6px;font-weight:600;text-align:right" title="Delivered after Count Out — next game">After Out</th>';
    html += '<th style="padding:6px;font-weight:600;text-align:right;color:var(--aramark-red)">Sold</th>';""")
rep("""      html += '<td data-label="Count In" style="padding:6px;text-align:right;font-weight:600">' + (it.countIn || '—') + '</td>';""",
    """      html += '<td data-label="Pre-game" style="padding:6px;text-align:right;color:var(--text-2)">' + (it.preRestock || '') + '</td>';
      html += '<td data-label="Count In" style="padding:6px;text-align:right;font-weight:600">' + (it.countIn || '—') + '</td>';""")
rep("""      html += '<td data-label="Count Out" style="padding:6px;text-align:right;font-weight:600">' + (it.countOut || '—') + '</td>';""",
    """      html += '<td data-label="Count Out" style="padding:6px;text-align:right;font-weight:600">' + (it.countOut || '—') + '</td>';
      html += '<td data-label="After Out" style="padding:6px;text-align:right;color:var(--text-3)">' + (it.afterCountOut || '') + '</td>';""")

t2 = re.sub(r"BUILD_TAG = '2026-1[12]-\d\d-fix-1\d\d'", "BUILD_TAG = '2026-12-12-fix-191'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
