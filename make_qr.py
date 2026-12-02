#!/usr/bin/env python3
"""Generate one QR per locale pointing to that locale's App Store URL."""
import sys, os
sys.path.insert(0, "/home/guotuzi/wallet-landing")
import segno, i18n
OUT = "/home/guotuzi/wallet-landing/assets/qr"
os.makedirs(OUT, exist_ok=True)
for loc, S in i18n.L.items():
    q = segno.make(S["store"], error="m")
    q.save(os.path.join(OUT, f"{loc}.png"), scale=6, border=2, dark="#0f1158", light="#ffffff")
    print(loc, "->", os.path.getsize(os.path.join(OUT, f"{loc}.png")), "bytes")
print("done", len(i18n.L))
