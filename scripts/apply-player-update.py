#!/usr/bin/env python3
"""Shrink the corner YouTube player back to the original 148x84 embed."""
from pathlib import Path

p = Path("index.html")
t = p.read_text(encoding="utf-8")

if "customBellDataUrl" not in t:
    raise SystemExit("school bell missing")

t = t.replace("width: 320px;", "width: 148px;", 1)
t = t.replace(
    "      height: 180px;\n      border: 0;\n      border-radius: 7px;\n      background: #000;",
    "      height: 84px;\n      border: 0;\n      border-radius: 7px;\n      background: #000;",
    1,
)
old = (
    "https://www.youtube-nocookie.com/embed/${id}?autoplay=1&mute=${mute}"
    "&controls=1&rel=0&playsinline=1&loop=1&playlist=${id}&enablejsapi=1"
)
new = (
    "https://www.youtube.com/embed/${id}?autoplay=1&mute=${mute}"
    "&controls=1&modestbranding=1&rel=0&fs=0&playsinline=1&iv_load_policy=3"
    "&loop=1&playlist=${id}&enablejsapi=1"
)
if old in t:
    t = t.replace(old, new, 1)

if "width: 148px;" not in t or "height: 84px;" not in t:
    raise SystemExit("player size was not applied")
if "youtube.com/embed/" not in t and "youtube-nocookie.com/embed/" not in t:
    raise SystemExit("youtube embed missing")

p.write_text(t, encoding="utf-8")
print("player updated", p.stat().st_size)
