# -*- coding: utf-8 -*-
"""Depo denetimi: betiklerin sözdizimi, kanit/ altındaki JSON dosyaları ve
skor.json ile olc-skor.py uyumu. Ek bağımlılık gerektirmez."""
import json, pathlib, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
KOK = pathlib.Path(__file__).resolve().parent.parent  # depo kökü
hatalar = []

for yol in sorted(KOK.glob("araclar/*.py")):
    try:
        compile(yol.read_bytes(), str(yol), "exec")
    except SyntaxError as e:
        hatalar.append(f"{yol.name}: {e}")

for yol in sorted(KOK.glob("kanit/**/*.json")):
    try:
        json.loads(yol.read_text(encoding="utf-8"))
    except ValueError as e:
        hatalar.append(f"{yol.relative_to(KOK)}: {e}")

skor = KOK / "kanit/tur-06/skor.json"
onceki = skor.read_bytes()
try:
    subprocess.run([sys.executable, str(KOK / "araclar/olc-skor.py")], check=True, capture_output=True)
    if json.loads(skor.read_bytes()) != json.loads(onceki):
        hatalar.append("skor.json, olc-skor.py çıktısıyla aynı değil")
finally:
    skor.write_bytes(onceki)

for h in hatalar:
    print("HATA:", h)
print("Denetim başarısız" if hatalar else "Denetim temiz")
sys.exit(1 if hatalar else 0)
