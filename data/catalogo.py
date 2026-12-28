"""Consolida los censos y las verificaciones en un catalogo para la vista de tarjetas.

Uso   python3 -I data/catalogo.py
Genera catalogo/catalogo.json y copia imagenes reducidas a catalogo/img/<slug>/.
"""
import json
import glob
import re
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "catalogo"
IMG = OUT / "img"

TIPO = {"apto_planos": "Apartamento sobre planos", "apto_terminado": "Apartamento terminado",
        "casa": "Casa", "lote": "Lote", "mixto": "Mixto"}

# Veredictos de verificaciones anteriores de esta sesion (por slug)
PREVIOS = {
    "castelo": "aceptable_con_verificaciones", "botanika": "aceptable_con_verificaciones",
    "doral-cartagena-dc": "recomendable", "doral-west-casas": "aceptable_con_verificaciones",
    "doral-west": "riesgoso", "palma-de-mallorca": "riesgoso", "windsor-villas": "riesgoso",
    "altorena": "descartar", "vantto-residences": "descartar", "szenza": "descartar",
    "veranorte": "descartar", "alicante-condominio": "descartar", "kanora-bay": "riesgoso",
    "heritage-karibana": "riesgoso", "las-palmas-condominio": "riesgoso",
    "prado-verde-le-perle": "riesgoso", "lagos-de-mozambique": "riesgoso",
    "playa-escondida": "riesgoso", "mar-de-kairos": "riesgoso", "brisas-de-cartagena": "aceptable_con_verificaciones",
}


def num(v):
    if isinstance(v, (int, float)):
        return v
    return None


def nombrada(s):
    s = (s or "").lower()
    if not s or s.startswith("no") or "no encontr" in s or "sin fiducia" in s or s.startswith("ninguna"):
        return False
    return True


def tiene_numero(s):
    return bool(re.search(r"(res\.?|resoluci[oó]n)\s*n?[°ºo.]*\s*\d{2,}", (s or "").lower()))


def puntaje(p):
    estado = (p.get("estado") or "").lower()
    if any(k in estado for k in ("terminado", "entregado", "reventa")):
        legal = 35
    elif nombrada(p.get("fiducia")):
        legal = 25
    else:
        legal = 5
    if tiene_numero(p.get("licencia")):
        legal = min(40, legal + 5)
    precio = num(p.get("precio_desde_cop"))
    if precio is None:
        pr = 8
    else:
        m = precio / 1e6
        pr = 25 if m <= 480 else 20 if m <= 620 else 10 if m <= 800 else 3 if m <= 1200 else 0
    r = (p.get("ruta_cotecmar") or {}).get("min_sin_trafico")
    if not p.get("antes_del_peaje", True):
        ru = 0
    elif r is None:
        ru = 6
    else:
        ru = 15 if r <= 35 else 12 if r <= 45 else 8 if r <= 55 else 4 if r <= 65 else 0
    fit = {"casa": 10, "lote": 8, "mixto": 8}.get(p.get("tipo"), 6)
    info = (4 if p.get("imagenes") else 0) + (3 if p.get("lat") else 0) + (3 if p.get("sitio_web") else 0)
    return legal + pr + ru + fit + info, {"legal": legal, "precio": pr, "ruta": ru, "producto": fit, "informacion": info}


def reducir(src, dst, ancho):
    try:
        im = Image.open(src)
        if src.suffix.lower() == ".svg":
            return None
        im = im.convert("RGBA" if dst.suffix == ".png" else "RGB")
        im.thumbnail((ancho, ancho))
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.suffix == ".png":
            im.save(dst, "PNG", optimize=True)
        else:
            im.save(dst, "JPEG", quality=72, optimize=True)
        return dst
    except Exception:
        return None


def main():
    proyectos = {}
    for f in sorted(glob.glob(str(REPO / "data/censo/*.json"))):
        for p in json.load(open(f))["proyectos"]:
            s = p["slug"]
            if s in proyectos:  # mismo proyecto en dos segmentos: completar campos vacios
                base = proyectos[s]
                for k, v in p.items():
                    if k in ("precio_desde_cop", "area_desde_m2") and isinstance(v, (int, float)) and isinstance(base.get(k), (int, float)):
                        base[k] = min(base[k], v)
                    elif k == "imagenes" and v:
                        base[k] = (base.get(k) or []) + v
                    elif base.get(k) in (None, "", [], "no encontrado") and v not in (None, "", []):
                        base[k] = v
                base["segmentos"].append(Path(f).stem)
            else:
                p["segmentos"] = [Path(f).stem]
                proyectos[s] = p
    verif = {Path(f).stem: json.load(open(f)) for f in glob.glob(str(REPO / "data/verificacion/*.json"))}
    salida = []
    for s, p in proyectos.items():
        v = verif.get(s)
        score, det = puntaje(p)
        veredicto = (v or {}).get("veredicto") or PREVIOS.get(s)
        if not p.get("antes_del_peaje", True):
            veredicto = "descartar"
        # imagenes: logo + hasta 3 fotos
        imgs = []
        logo = None
        for im in p.get("imagenes") or []:
            src = REPO / im["archivo"]
            if not src.exists():
                continue
            if im.get("tipo") == "logo" and not logo:
                if src.suffix.lower() == ".svg":
                    dst = IMG / s / ("logo.svg")
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(src.read_bytes())
                    logo = f"img/{s}/logo.svg"
                elif reducir(src, IMG / s / "logo.png", 360):
                    logo = f"img/{s}/logo.png"
            elif im.get("tipo") != "logo" and len(imgs) < 3:
                dst = IMG / s / f"f{len(imgs) + 1}.jpg"
                if reducir(src, dst, 800):
                    imgs.append({"src": f"img/{s}/{dst.name}", "tipo": im.get("tipo"), "desc": im.get("descripcion", "")})
        ruta = p.get("ruta_cotecmar") or {}
        rub = (v or {}).get("rubrica") or {}
        salida.append({
            "slug": s, "nombre": p.get("nombre"), "tipo": p.get("tipo"), "tipo_txt": TIPO.get(p.get("tipo"), p.get("tipo")),
            "segmentos": p["segmentos"], "desarrollador": p.get("desarrollador") or p.get("constructora"),
            "macroproyecto": p.get("macroproyecto"), "ubicacion": p.get("ubicacion"), "lat": p.get("lat"), "lon": p.get("lon"),
            "antes_del_peaje": p.get("antes_del_peaje", True), "estado": p.get("estado"), "entrega": p.get("entrega"),
            "precio_desde": num(rub.get("precio_confirmado_cop")) or num(p.get("precio_desde_cop")),
            "precio_hasta": num(p.get("precio_hasta_cop")),
            "area_desde": num(rub.get("area_m2")) or num(p.get("area_desde_m2")), "area_hasta": num(p.get("area_hasta_m2")),
            "precio_m2": num(rub.get("precio_m2_cop")) or num(p.get("precio_m2_cop")),
            "habitaciones": p.get("habitaciones"), "forma_pago": p.get("forma_pago"),
            "fiducia": p.get("fiducia"), "licencia": p.get("licencia"), "renta_corta": rub.get("renta_corta") or p.get("renta_corta"),
            "administracion": num(rub.get("administracion_cop")) or num(p.get("administracion_cop")),
            "distancia_mar": p.get("distancia_mar"), "amenidades": (p.get("amenidades") or [])[:8],
            "ruta_km": ruta.get("km"), "ruta_min": rub.get("ruta_min_sin_trafico") or ruta.get("min_sin_trafico"),
            "ruta_pico": ruta.get("min_hora_pico_estimado"),
            "sitio_web": p.get("sitio_web"), "fuentes": (p.get("fuentes") or [])[:4],
            "alertas": ((v or {}).get("alertas") or p.get("alertas") or [])[:4],
            "dudas": ((v or {}).get("dudas_para_el_comprador") or p.get("dudas") or [])[:4],
            "resumen": (v or {}).get("resumen"), "verificado": bool(v), "rubrica": rub,
            "veredicto": veredicto, "puntaje": score, "detalle": det, "logo": logo, "fotos": imgs,
        })
    orden = {"recomendable": 0, "aceptable_con_verificaciones": 1, None: 2, "riesgoso": 3, "descartar": 4}
    salida.sort(key=lambda x: (orden.get(x["veredicto"], 2), -x["puntaje"]))
    OUT.mkdir(exist_ok=True)
    (OUT / "catalogo.json").write_text(json.dumps(salida, ensure_ascii=False), encoding="utf-8")
    n = sum(len(x["fotos"]) + (1 if x["logo"] else 0) for x in salida)
    print(len(salida), "proyectos,", n, "imagenes")


if __name__ == "__main__":
    main()
