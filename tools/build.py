"""Unpack the 15 original embedded assets and rebuild the standalone viewer."""
import argparse
import hashlib
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "src/viewer.html.in"
ASSETS = ROOT / "src/assets"
ORIGINAL = ROOT / "Gukhwa-360.html"
DIST = ROOT / "build/Gukhwa-360.html"
IMAGE = re.compile(r"data:image/(png|webp);base64,([A-Za-z0-9+/=]+)'")

RELEASE_SHA256 = "5068fce615f2d3ae9a2414587ce88b5e43db6f07b4c5aa55f8111724db6edf5c"

def unpack():
    names = IMAGE.findall(TEMPLATE.read_text(encoding="utf-8"))
    html = ORIGINAL.read_text(encoding="utf-8")
    external = IMAGE.findall((ROOT / "Gukhwa-assets.js").read_text(encoding="utf-8"))
    images = external + IMAGE.findall(html)
    if len(names) != 15 or len(images) != len(names):
        raise ValueError("Expected 15 original image slots")
    ASSETS.mkdir(exist_ok=True)
    for (kind, name), (mime, data) in zip(names, images):
        if kind != mime:
            raise ValueError(name)
        dest = ASSETS / f"{name}.{kind}"
        if not dest.exists():
            dest.write_bytes(base64.b64decode(data, validate=True))
    print("Assets ready in src/assets (existing files preserved)")

def embed(match):
    kind, name = match.groups()
    asset = ASSETS / f"{name}.{kind}"
    data = base64.b64encode(asset.read_bytes()).decode("ascii")
    return f"data:image/{kind};base64,{data}'"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--unpack", action="store_true")
    parser.add_argument("--verify", action="store_true")
    opts = parser.parse_args()
    if opts.unpack or not ASSETS.exists():
        unpack()
    DIST.parent.mkdir(exist_ok=True)
    DIST.write_bytes(IMAGE.sub(embed, TEMPLATE.read_text(encoding="utf-8")).encode())
    if opts.verify and hashlib.sha256(DIST.read_bytes()).hexdigest() != RELEASE_SHA256:
        raise SystemExit("Build differs from original release")
    print(DIST)
