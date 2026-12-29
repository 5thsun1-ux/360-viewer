"""Rebuild the interactive guide from Markdown using the approved layout and captures."""
import json
import re
import subprocess
from build import ROOT

docs = ROOT / "docs"
target = ROOT / "build/Gukhwa-360-Guide.html"
source = (docs / target.name).read_text(encoding="utf-8")
md = (docs / "Gukhwa-360-Guide.md").read_text(encoding="utf-8")
body = subprocess.check_output(["pandoc","-f","gfm","-t","html5","--wrap=none"],input=md.encode()).decode()
parts = re.split('<h2 id="[^"]+">', body)
titles = re.findall('<h2 id="[^"]+">(.*?)</h2>',body,re.S)
if len(titles) != 11:
    raise ValueError("Expected the original eleven sections")
figures = re.findall("<figure>.*?</figure>",source,re.S)
parts[0] += figures[0]
parts[5] += source[source.index('<div class="demo">'):source.index('<h2 id="s6">')]
parts[7] = parts[7].replace("<h3", figures[1]+"<h3",1)
body = parts[0]+''.join(f'<h2 id="s{i}">'+p for i,p in enumerate(parts[1:],1))
body = body.replace('<table>','<div class="table"><table>').replace('</table>','</table></div>')
nav = ''.join(f'<a href="#s{i}">{t}</a>' for i,t in enumerate(titles,1))
source = source[:source.index('<a href="#s1">')] + nav + source[source.index("</nav>"):]
source = source[:source.index("<h1 ")] + body + source[source.index("</main>"):]
source = source[:source.index("const source=")] + "const source=" + json.dumps(md,ensure_ascii=False).replace("</","<\\/") + source[source.index(",sheets="):]
target.parent.mkdir(exist_ok=True)
target.write_text(source,encoding="utf-8")
print(target)
