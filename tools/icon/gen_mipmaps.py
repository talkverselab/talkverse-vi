# -*- coding: utf-8 -*-
"""icon_full.png / icon_fg.png -> Android mipmap PNG (밀도별)."""
import os
from PIL import Image

RES = r"C:\Users\Johnjeon\talkverse\en\android\app\src\main\res"
ICO = r"C:\Users\Johnjeon\talkverse\en\tools\icon"
full = Image.open(os.path.join(ICO,"icon_full.png")).convert("RGBA")
fg   = Image.open(os.path.join(ICO,"icon_fg.png")).convert("RGBA")

# (dir, legacy px, adaptive-foreground px[108dp bleed])
DENS = {"mdpi":(48,108),"hdpi":(72,162),"xhdpi":(96,216),"xxhdpi":(144,324),"xxxhdpi":(192,432)}

def save(img, size, path):
    img.resize((size,size), Image.LANCZOS).save(path)

for d,(leg,adp) in DENS.items():
    p = os.path.join(RES, f"mipmap-{d}")
    os.makedirs(p, exist_ok=True)
    save(full, leg, os.path.join(p,"ic_launcher.png"))
    save(full, leg, os.path.join(p,"ic_launcher_round.png"))
    save(fg,   adp, os.path.join(p,"ic_launcher_foreground.png"))
    print(f"  mipmap-{d}: legacy {leg} · fg {adp}")

# Play 스토어 미리보기 512
save(full, 512, os.path.join(ICO,"playstore_512.png"))
print("[ok] mipmaps + playstore_512.png")
