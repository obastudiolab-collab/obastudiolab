#!/usr/bin/env python3
"""Post de Instagram (carrusel 1080x1350): mantenemos la estrella Michelin.
1 · sala con la insignia grande · 2 · un pase completo con la insignia pequeña.

    python3 campanas/michelin-2027-post/build.py
"""
import pathlib, subprocess, shutil

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / "png"
TMP = HERE / ".html"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

SALA = (HERE / "sala-encuadre.jpg").as_uri()
PASE = (ROOT / "imagenes/oba-restaurante.jpg").as_uri()
PREMIOS = (ROOT / "imagenes/oba-premios.png").as_uri()  # blanco sobre transparente; la estrella es el primer logo
LOGO = (ROOT / "imagenes/oba-logo.png").as_uri()

# Recorte de la estrella dentro de oba-premios.png (3242x939): x 23–695, y 139–857
SX, SY, SW, SH, PW = 23, 139, 672, 718, 3242

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700&display=block');
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1080px; height: 1350px; overflow: hidden; }
body { font-family: 'Archivo', 'Helvetica Neue', Arial, sans-serif; color: #fff; background: #141110; position: relative; }
.photo { position: absolute; inset: 0; background-size: cover; background-position: center; }
.shade { position: absolute; inset: 0; }
.star { position: relative; overflow: hidden; margin: 0 auto; }
.star img { position: absolute; display: block; }
.badge { position: absolute; left: 0; right: 0; text-align: center; }
.kicker { font-weight: 700; font-size: 26px; letter-spacing: 0.3em; }
.title { font-weight: 500; font-size: 92px; line-height: 1.04; letter-spacing: -0.01em; }
.sub { font-size: 32px; line-height: 1.4; color: rgba(255,255,255,0.86); }
.rule { width: 80px; height: 3px; background: #806148; margin: 30px auto; }
.logo { position: absolute; left: 50%; transform: translateX(-50%); width: 130px; }
.logo img { width: 100%; display: block; }
"""

def star(h):
    s = h / SH
    return (f'<div class="star" style="width:{SW*s:.0f}px;height:{h}px">'
            f'<img src="{PREMIOS}" style="width:{PW*s:.0f}px;left:-{SX*s:.0f}px;top:-{SY*s:.0f}px"></div>')

def bg(src, pos, grad):
    return (f'<div class="photo" style="background-image:url({src});background-position:{pos}"></div>'
            f'<div class="shade" style="background:{grad}"></div>')

S = {
    # Sala con el encuadre de la ficha de la Guía Michelin: oba-fondo-principal ampliada
    # con IA (Magnific) a 4:5 (imagenes/oba-sala-vertical-ia.jpg) y recortada (sala-encuadre.jpg).
    "1-sala": bg(SALA, "center", "linear-gradient(180deg, rgba(20,17,16,0.7) 0%, rgba(20,17,16,0.15) 30%, "
                 "rgba(20,17,16,0) 70%, rgba(20,17,16,0.55) 100%)") + f"""
<div class="badge" style="top:90px">
  {star(110)}
</div>
<div class="logo" style="bottom:70px"><img src="{LOGO}"></div>""",

    "2-pase": bg(PASE, "center 60%", "linear-gradient(180deg, rgba(20,17,16,0.7) 0%, rgba(20,17,16,0.15) 30%, "
                 "rgba(20,17,16,0) 70%, rgba(20,17,16,0.55) 100%)") + f"""
<div class="badge" style="top:90px">
  {star(110)}
</div>
<div class="logo" style="bottom:70px"><img src="{LOGO}"></div>""",
}

def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    TMP.mkdir(exist_ok=True)
    for name, body in S.items():
        h = TMP / f"{name}.html"
        h.write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
        png = OUT / f"{name}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--force-device-scale-factor=1",
                        "--window-size=1080,1350", "--virtual-time-budget=4000",
                        f"--screenshot={png}", h.as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(png.relative_to(ROOT))

if __name__ == "__main__":
    main()
