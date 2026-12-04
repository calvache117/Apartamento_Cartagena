"""Consolida los resultados de los agentes y calcula la puntuacion de cada opcion.

Uso   python3 data/puntuar.py   genera data/opciones.json y data/ranking.md
Los pesos estan en PESOS. Cambialos y vuelve a correrlo.
"""
import json
from pathlib import Path

BASE = Path(__file__).parent
PESOS = {  # suman 100
    "precio": 25,
    "desplazamiento": 20,
    "espacio": 15,
    "amenidades": 15,
    "valor_m2": 10,
    "confiabilidad": 15,
}
# minutos estimados a COTECMAR Mamonal en hora pico (estimaciones de los agentes, sin medir)
MINUTOS = {"Bosque y Ceballos": 35, "Manga": 40, "Parque Heredia": 50, "Turbaco": 50,
           "Crespo": 60, "Zona Norte": 62}
ARCHIVOS = ["manga", "crespo", "zona_norte", "bosque_ceballos", "oriente_turbaco"]


def clamp(x, lo=0.0, hi=10.0):
    return max(lo, min(hi, x))


def zona_de(archivo, item):
    if archivo == "oriente_turbaco":
        return "Turbaco" if "turbaco" in (item.get("barrio") or "").lower() else "Parque Heredia"
    return json.loads((BASE / "raw" / f"{archivo}.json").read_text())["zone"]


def puntuar(x, zona):
    p = x["price_cop"] / 1e6
    area = x.get("area_m2")
    s = {}
    s["precio"] = clamp((430 - p) / 130 * 10)
    s["desplazamiento"] = clamp((70 - MINUTOS[zona]) / 40 * 10)
    if area:
        s["espacio"] = clamp((area - 50) / 50 * 10)
    else:
        s["espacio"] = 4
    am = 3 * bool(x.get("pool")) + 2 * bool(x.get("gym")) + 3 * bool(x.get("sea_view")) + 2 * bool(x.get("near_sea"))
    s["amenidades"] = clamp(am)
    if area:
        s["valor_m2"] = clamp((6.5 - p / area) / 3.5 * 10)
    else:
        s["valor_m2"] = 4
    conf = 10 - 1.2 * len(x.get("red_flags") or [])
    fecha = x.get("listing_date") or ""
    if not fecha or fecha < "2026-06":
        conf -= 2.5
    if not x.get("parking"):
        conf -= 3
    s["confiabilidad"] = clamp(conf)
    total = sum(s[k] * PESOS[k] / 10 for k in PESOS)
    return round(total, 1), {k: round(v, 1) for k, v in s.items()}


def main():
    opciones = []
    for a in ARCHIVOS:
        d = json.loads((BASE / "raw" / f"{a}.json").read_text())
        for x in d["listings"]:
            zona = zona_de(a, x)
            total, det = puntuar(x, zona)
            opciones.append({
                "id": x["id"], "zona": zona, "barrio": x.get("barrio"), "titulo": x.get("title"),
                "url": x.get("url"), "fuente": x.get("source"), "tipo": x.get("property_type", "apartamento"),
                "precio_m": round(x["price_cop"] / 1e6, 1), "area_m2": x.get("area_m2"),
                "habitaciones": x.get("bedrooms"), "banos": x.get("bathrooms"), "parqueaderos": x.get("parking"),
                "admin": x.get("admin_fee_cop"), "estrato": x.get("estrato"), "piso": x.get("floor"),
                "antiguedad": x.get("year_built"), "piscina": x.get("pool"), "gimnasio": x.get("gym"),
                "vista_mar": x.get("sea_view"), "cerca_mar": x.get("near_sea"),
                "lat": x.get("lat"), "lon": x.get("lon"), "precision": x.get("coords_precision"),
                "contacto": x.get("contact_name_or_agency"), "telefono": x.get("contact_phone_public"),
                "fecha_anuncio": x.get("listing_date"), "sobre_presupuesto": x.get("over_budget"),
                "alertas": x.get("red_flags") or [], "notas": x.get("notes"),
                "minutos_cotecmar": MINUTOS[zona], "puntaje": total, "detalle": det,
            })
    opciones.sort(key=lambda o: -o["puntaje"])
    (BASE / "opciones.json").write_text(json.dumps(opciones, ensure_ascii=False, indent=1), encoding="utf-8")

    L = ["# Ranking de opciones\n", "Pesos " + ", ".join(f"{k} {v}" for k, v in PESOS.items()) + ".\n",
         "| # | Puntaje | Id | Zona | Precio M | m2 | Hab | Piscina | Gym | Alertas |", "|---|---|---|---|---|---|---|---|---|---|"]
    for i, o in enumerate(opciones, 1):
        L.append(f"| {i} | {o['puntaje']} | [{o['id']}]({o['url']}) | {o['zona']} | {o['precio_m']} | {o['area_m2'] or '?'} | "
                 f"{o['habitaciones'] or '?'} | {'si' if o['piscina'] else ''} | {'si' if o['gimnasio'] else ''} | {len(o['alertas'])} |")
    (BASE / "ranking.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:25]))


if __name__ == "__main__":
    main()
