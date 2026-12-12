"""Build index.html (the GitHub Pages site) from src/critter-clash.html.

src/critter-clash.html is the game's page content: the same file is published as the Claude artifact.
This script wraps it in a full HTML document and adds a background loader for the PeerJS library, which online play uses
when the game runs outside Claude. Run:  python3 build.py
"""
from pathlib import Path

ROOT = Path(__file__).parent
game = (ROOT / "src" / "critter-clash.html").read_text(encoding="utf-8")

head = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#120d22">
<!-- added to the Home Screen (iPhone, Android), the game opens full screen with no browser bars -->
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<meta name="apple-mobile-web-app-title" content="Critter Clash">
<style>
:root{color-scheme:dark;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
/* the whole page (including the safe-area strips above and below the game) opts out of browser zoom and pan gestures */
html,body{touch-action:none;overscroll-behavior:none;background:#120d22}
body{margin:0;font:14px system-ui,sans-serif}
img{max-width:100%}
[hidden]{display:none!important}
</style>
<script>
/* PeerJS (online play) loads in the background. A plain script tag here would hold the whole page,
   menu included, until unpkg answers, so a slow or blocked network showed a blank screen.
   The game calls window.loadPeer() again when MULTIPLAYER needs it. */
window.loadPeer = (() => {
  let p = null;
  return () => p || (p = new Promise(res => {
    if(window.Peer) return res(true);
    const s = document.createElement('script');
    s.src = 'https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js'; s.async = true;
    const fail = () => { clearTimeout(t); p = null; s.remove(); res(false); };
    const t = setTimeout(fail, 15000);
    s.onload = () => { clearTimeout(t); res(!!window.Peer); };
    s.onerror = fail;
    document.head.appendChild(s);
  }));
})();
window.loadPeer();
</script>
</head>
<body>
"""
tail = "\n</body>\n</html>\n"
(ROOT / "index.html").write_text(head + game + tail, encoding="utf-8")
print("Wrote index.html")
