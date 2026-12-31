# Builds the app from src/src.html.  Run from anywhere:  python3 src/build.py
#   ../index.html + ../sw.js  -> the installable app (GitHub Pages serves the repo root)
#   artifact.html             -> the same editor for the claude.ai artifact
import hashlib, os
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
s = open(os.path.join(here, "src.html")).read()
open(os.path.join(here, "artifact.html"), "w").write(s)
ver = hashlib.sha256(s.encode()).hexdigest()[:10]
head = """<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#111114">
<meta name="mobile-web-app-capable" content="yes">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
"""
reg = """<script>
// installable app: offline copy + automatic updates
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").then(r => {
  r.addEventListener("updatefound", () => { const w = r.installing; if (!w) return;
    w.addEventListener("statechange", () => { if (w.state === "activated" && navigator.serviceWorker.controller) toast("✨ App updated — close and reopen it to get the new version", 6000); }); });
}).catch(() => {});
</script>
"""
a = s.replace("<title>HistGist Mobile Editor</title>", "<title>HistGist Editor</title>\n" + head, 1).replace("</body>", reg + "</body>", 1)
assert a.count('rel="manifest"') == 1 and a.count("sw.js") == 1
open(os.path.join(root, "index.html"), "w").write(a.replace("__APPVER__", ver))
open(os.path.join(root, "sw.js"), "w").write(open(os.path.join(here, "sw.template.js")).read().replace("__VER__", ver))
print("built version", ver)
