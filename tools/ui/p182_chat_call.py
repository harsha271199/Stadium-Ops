"""fix-182: ONE floating button for chat + call, chat screen and contacts list = Chat.dc.html look.
- The red "Chat" pill (or "Call" for people without chat) is back; the separate 📞 button never shows.
  Inside chat, the Call tab opens the emergency numbers — one button, both jobs.
- Chat screen: mockup header, Chat / Call tabs, dark "mine" bubbles, white "theirs" bubbles,
  request buttons and To: chips as pills, round red Send.
- Contacts list: clean rows with a red-outline Call button.
Same functions, same messages, same alerts. Alerts/contacts pop-ups stay off (UI_QUIET)."""
import sys, re
path = sys.argv[1]; t = open(path, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global t
    n = t.count(old)
    if n != cnt: raise SystemExit(f'anchor count {n}: {old[:90]!r}')
    t = t.replace(old, new)
SV = lambda d, w=20: f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
CHAT_IC = SV('<path d="M4 5h16v11H9l-5 4z"/>')
CALL_IC = SV('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>')

CSS = r'''
  /* fix-182: one floating Chat / Call button */
  body.ui-quiet #float-contact-btn.visible{display:flex!important}
  #float-sos-btn{display:none!important}
  .float-contact{background:#C8102E;height:52px;padding:0 20px 0 16px;gap:8px;font-size:16px;font-weight:800;box-shadow:0 0 0 5px rgba(200,16,46,.15),0 6px 16px rgba(0,0,0,.18)}
  .float-contact #fc-icon{display:flex;align-items:center}
  .float-contact .fc-label{display:inline!important}
  #screen-chat .chat-req-label{flex-basis:100%}
  .float-contact.active{background:#fff;color:#C8102E}
  /* chat screen */
  #screen-chat .page-header{background:var(--bg-card);border-bottom:1px solid var(--border);padding:14px 16px;gap:12px;align-items:center}
  #screen-chat .page-header .back-btn{width:44px;height:44px;min-width:44px;border-radius:12px;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text);display:flex;align-items:center;justify-content:center;font-size:0;padding:0}
  #screen-chat .page-header .back-btn::after{content:none;display:none}
  #screen-chat .page-header .back-btn svg{width:22px;height:22px}
  #screen-chat .page-title{font-size:20px;font-weight:800;color:var(--text)}
  #screen-chat .page-sub{font-size:13px;color:var(--text-2)}
  #screen-chat .content{max-width:720px;margin:0 auto;width:100%;box-sizing:border-box}
  #screen-chat .chat-tabs{display:grid;grid-template-columns:1fr 1fr;gap:4px;background:var(--bg-elevated);border-radius:14px;padding:4px;margin-bottom:12px}
  #screen-chat .chat-tabs:has(#chat-tab-sclogins:not([style*="none"])){grid-template-columns:1fr 1fr 1fr}
  #screen-chat .chat-tabs .chip{margin:0;min-height:44px;border:0;border-radius:11px;background:transparent;color:var(--text-2);font-size:15px;font-weight:800;justify-content:center}
  #screen-chat .chat-tabs .chip.selected{background:var(--bg-card);color:var(--text);box-shadow:0 1px 3px rgba(0,0,0,.1)}
  #screen-chat #chat-who{border-radius:14px!important;font-size:13px!important}
  #screen-chat .cb{border-radius:18px;font-size:15.5px;padding:10px 14px 7px;box-shadow:none}
  #screen-chat .cb.mine{background:#16181D;color:#fff;border-bottom-right-radius:6px}
  [data-theme="dark"] #screen-chat .cb.mine{background:#fff;color:#16181D}
  #screen-chat .cb.theirs{background:var(--bg-card);border:1px solid var(--border);border-bottom-left-radius:6px}
  #screen-chat .cm-av{width:34px;height:34px;flex:0 0 34px;font-size:12px}
  #screen-chat .chat-compose{background:var(--bg-card);border-top:1px solid var(--border);padding:10px 0 calc(10px + env(safe-area-inset-bottom))}
  #screen-chat .chat-req-label{font-size:12px;letter-spacing:.04em;color:var(--text-2);margin-bottom:2px}
  #screen-chat .chat-req{display:flex;flex-wrap:wrap;gap:8px}
  #screen-chat .chat-req button{border:1px solid #B9C7EE;background:var(--bg-card);color:#163E91;border-radius:999px;padding:0 14px;min-height:40px;font-size:14px;font-weight:800}
  #screen-chat .chat-req button span{display:none}
  [data-theme="dark"] #screen-chat .chat-req button{color:#9DB8FF;border-color:rgba(157,184,255,.4)}
  #screen-chat .chat-quick .chip{border-radius:999px;min-height:38px;font-weight:700}
  #screen-chat .chat-to .chip{border-radius:999px;min-height:40px;font-weight:800;border:1px solid var(--border-strong);background:var(--bg-card);color:var(--text)}
  #screen-chat .chat-to .chip.selected{background:#16181D;border-color:#16181D;color:#fff}
  [data-theme="dark"] #screen-chat .chat-to .chip.selected{background:#fff;border-color:#fff;color:#16181D}
  #screen-chat .chat-compose textarea{border-radius:14px;min-height:50px;padding:13px 14px}
  #screen-chat #chat-send-btn{width:50px!important;min-width:50px;height:50px!important;padding:0!important;border-radius:14px;background:#C8102E;font-size:0;display:flex;align-items:center;justify-content:center;box-shadow:none}
  #screen-chat #chat-send-btn svg{width:22px;height:22px}
  /* contacts list */
  .contact-popup{border-radius:22px 22px 0 0;padding:20px 16px calc(20px + env(safe-area-inset-bottom))}
  .contact-popup-item{background:var(--bg-card);border:1px solid var(--border);border-radius:16px;padding:12px 14px;gap:12px}
  .contact-popup-item .cp-icon{width:44px;height:44px;min-width:44px;border-radius:12px;background:var(--bg-elevated);display:flex;align-items:center;justify-content:center;font-size:22px}
  .contact-popup-item .cp-name{font-size:16px;font-weight:800}
  .contact-popup-item .cp-role{font-size:12px;font-weight:700;letter-spacing:.03em;color:var(--text-2)}
  .contact-popup-item .cp-phone{font-size:14px;color:var(--text-2)}
  .contact-popup-item .cp-call{background:var(--bg-card)!important;color:#C8102E!important;border:2px solid #C8102E!important;border-radius:999px!important;min-height:44px;padding:0 16px!important;font-weight:800;box-shadow:none!important}
'''
i = t.index('</style>'); t = t[:i] + CSS + t[i:]

# floating button: SVG icon instead of emoji; chat holds the call list, no second button
rep("  if(ic)ic.textContent=chat?'💬':'📞';\n  if(lb)lb.textContent=chat?'Chat':'Contacts';",
    "  if(ic)ic.innerHTML=chat?'" + CHAT_IC + "':'" + CALL_IC + "';\n  if(lb)lb.textContent=chat?'Chat':'Call';")
# chat screen header + tabs
a = t.index('<div class="screen" id="screen-chat">'); b = t.index('<!-- ============ INVENTORY TRACKER', a)
blk = t[a:b]
for old, new in [('onclick="chatBack()">←</div>', 'onclick="chatBack()">' + SV('<path d="M15 18l-6-6 6-6"/>', 22) + '</div>'),
                 ('onclick="chatShowTab(\'chat\')">💬 Chat</button>', 'onclick="chatShowTab(\'chat\')">Chat</button>'),
                 ('onclick="showContactPopup()">📞 Call · emergency numbers</button>', 'onclick="showContactPopup()">Call</button>'),
                 ('onclick="showScLogins()">🏪 Sign-in help &amp; QR</button>', 'onclick="showScLogins()">Sign-in help</button>'),
                 ('placeholder="Type a message… (e.g. Refund $12 hot dog)"', 'placeholder="Type a message"'),
                 ('onclick="chatSend()">Send</button>', 'onclick="chatSend()" aria-label="Send">' + SV('<path d="M4 12l16-8-6 16-2-7z"/>', 22) + '</button>')]:
    if blk.count(old) != 1: raise SystemExit('chat anchor ' + old[:50])
    blk = blk.replace(old, new)
t = t[:a] + blk + t[b:]
rep("document.getElementById('chat-title').textContent = '💬 ' + stand;", "document.getElementById('chat-title').textContent = stand;")
rep("'<div class=\"chat-req-label\">NEED A SUPERVISOR FOR…</div>'", "'<div class=\"chat-req-label\">NEED SOMETHING? ONE TAP SENDS IT</div>'")
rep("${c.phone?'📞 Call':'—'}", "${c.phone?'Call':'—'}")
t2 = re.sub(r"BUILD_TAG = '2026-11-2\d-fix-1\d\d'", "BUILD_TAG = '2026-11-29-fix-182'", t, count=1)
assert t2 != t; t = t2
open(path, 'w', encoding='utf-8').write(t); print('ok', path)
