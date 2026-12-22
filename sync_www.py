#!/usr/bin/env python3
"""Sync packaged www/ from latest Agent Bazaar source, carefully.

Source of truth: ~/workspace/agent-bazaar/
(live at https://rishijaishankarjayapriya.github.io/agent-bazaar/)

Packaged-copy-only changes (live web source untouched):
1) Privacy link injected before </body> if missing (Play requires a
   reachable privacy policy inside the app).
2) Service-worker unregister guard in native shell (SW must not fight
   Capacitor asset serving). sw.js itself is NOT packaged.
3) manifest icons rewritten to packaged PNG icons (192/512/maskable).
Copies: index.html, app.js, core.js, styles.css, manifest.webmanifest,
icon.svg, privacy.html. PNG icons must already exist in www/
(regenerate with make_store_assets.py).
"""
import json
import os
import shutil
import sys

ROOT = os.path.expanduser("~/workspace/agent-bazaar-play")
SRC = os.path.expanduser("~/workspace/agent-bazaar")
WWW = os.path.join(ROOT, "www")

PRIVACY_LINK = (
    '<a href="privacy.html" style="position:fixed;left:10px;'
    'bottom:calc(76px + env(safe-area-inset-bottom));z-index:60;'
    'font-size:11px;color:#123332;background:rgba(247,240,225,.94);'
    'border:1px solid #123332;'
    'padding:4px 8px;border-radius:999px;text-decoration:none">Privacy</a>'
)
SW_GUARD = (
    "<script>if(window.Capacitor&&navigator.serviceWorker){"
    "navigator.serviceWorker.getRegistrations().then(rs=>rs.forEach(r=>r.unregister()))}"
    "</script>"
)


def inject_before_body_end(html: str, snippet: str) -> str:
    if "</body>" not in html:
        sys.exit("ERROR: no </body> in source index.html; refusing to sync")
    head, tail = html.rsplit("</body>", 1)
    return head + snippet + "</body>" + tail


def main() -> None:
    os.makedirs(WWW, exist_ok=True)
    html = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
    if "privacy.html" not in html:
        html = inject_before_body_end(html, PRIVACY_LINK)
    if "getRegistrations" not in html:
        html = inject_before_body_end(html, SW_GUARD)
    with open(os.path.join(WWW, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)

    for name in ("app.js", "core.js", "styles.css", "icon.svg", "privacy.html"):
        shutil.copy(os.path.join(SRC, name), os.path.join(WWW, name))

    man = json.load(open(os.path.join(SRC, "manifest.webmanifest"), encoding="utf-8"))
    man["icons"] = [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ]
    with open(os.path.join(WWW, "manifest.webmanifest"), "w", encoding="utf-8") as f:
        json.dump(man, f, indent=1)

    for icon in ("icon-192.png", "icon-512.png", "icon-maskable-512.png"):
        if not os.path.exists(os.path.join(WWW, icon)):
            sys.exit(f"ERROR: packaged icon missing: www/{icon} (run make_store_assets.py)")
    print(f"synced www/index.html ({len(html.encode('utf-8'))} bytes) from source")


if __name__ == "__main__":
    main()
