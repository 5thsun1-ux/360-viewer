"""Exercise all Gukhwa Blue v8 combinations and create a local comparison report."""
import base64
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from build import ROOT, DIST

OUT = ROOT / "build"
errors = []
sheets = []
if not DIST.exists():
    raise SystemExit("Run python tools/build.py first")
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page(viewport={"width":1080, "height":820}, has_touch=True)
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(DIST.as_uri())
    page.wait_for_selector("nav button")
    for width,height in [(1080,820),(390,844),(800,390)]:
        page.set_viewport_size({"width":width,"height":height})
        before = page.evaluate("stage.toDataURL()")
        page.tap("#skirt")
        if page.evaluate("stage.toDataURL()") == before:
            raise RuntimeError("Skirt did not change")
        page.tap("#skirt")
        if page.evaluate("stage.toDataURL()") != before:
            raise RuntimeError("Skirt did not reset")
    page.evaluate((ROOT / "tools/inspect.js").read_text(encoding="utf-8"))
    for hair in range(6):
        for outfit in range(8):
            differences = page.evaluate("([h,k])=>renderAudit(h,k)", [hair,outfit])
            if differences:
                errors.append([hair,outfit,differences])
        sheet = page.evaluate("grid.toDataURL('image/jpeg',.92)")
        sheets.append(sheet)
        (OUT / f"sheet-{hair}.jpg").write_bytes(base64.b64decode(sheet.split(",")[1]))
        print(f"Checked {(hair+1)*72}/432")
    browser.close()

# Keep the Blue v8 release for the comparison baseline. Drop historical crops.
html = (ROOT / "Gukhwa-check.html").read_text(encoding="utf-8")
start = html.index("const sheets=") + len("const sheets=")
old, length = json.JSONDecoder().raw_decode(html[start:])
html = html[:start] + json.dumps(old[6:] + sheets) + html[start+length:]
html = html[:html.index('<section id="shoulder"')] + "<p>수정 전은 Blue v8, 수정 후는 로컬 빌드입니다.</p>" + '<div id=grid></div><p id=note></p>' + html[html.index("<dialog"):]
(OUT / "Gukhwa-check.html").write_text(html, encoding="utf-8")
(OUT / "errors.json").write_text(json.dumps(errors, ensure_ascii=False), encoding="utf-8")
if errors:
    raise SystemExit("See build/errors.json for neck differences or runtime errors")
print("Passed. Review build/Gukhwa-check.html for visual issues.")
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page()
    page.goto((OUT / "Gukhwa-check.html").as_uri())
    if page.locator("#grid button").count() != 9:
        raise RuntimeError("Comparison report failed to load")
    page.locator("#grid button").first.click()
    page.locator("#flip").click()
    browser.close()
