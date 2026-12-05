"""Consolida los lotes de la Zona Norte y calcula su puntaje.

Uso   python3 data/puntuar_lotes.py   genera data/lotes.json y data/ranking_lotes.md
Pesos ajustados a la preferencia por condominio. Suman 100.
"""
import json
from pathlib import Path

BASE = Path(__file__).parent
PESOS = {"precio": 25, "juridico": 20, "servicios": 15, "desplazamiento": 10,
         "mar": 15, "tamano": 10, "confiabilidad": 5}  # ajustados 2026-12-05: prefiere condominio, acepta 40-50 min
# minutos estimados a COTECMAR Mamonal (estimaciones de los agentes, sin medir)
MINUTOS = [("boquilla", 50), ("cielo mar", 50), ("morros", 50), ("serena", 57), ("szenza", 57),
           ("manzanillo", 57), ("tierra baja", 55), ("anillo vial", 55), ("pontezuela", 62),
           ("bayunca", 62), ("veranorte", 62), ("vera-norte", 62), ("barcelona", 68),
           ("karibana", 68), ("punta canoa", 68), ("arroyo", 85)]


def clamp(x, lo=0.0, hi=10.0):
    return max(lo, min(hi, x))


def texto(x):
    partes = [x.get("title"), x.get("condominio"), x.get("barrio"), x.get("land_use"),
              x.get("title_status"), x.get("notes"), x.get("construction_rules")] + (x.get("red_flags") or [])
    return " ".join(str(p) for p in partes if p).lower()


def minutos(x):
    t = f"{x.get('condominio') or ''} {x.get('barrio') or ''}".lower()
    return next((m for k, m in MINUTOS if k in t), 60)


def puntuar(x):
    p = x["price_cop"] / 1e6
    area = x.get("area_m2") or 0
    t = texto(x)
    s = {}
    s["precio"] = clamp((300 - p) / 150 * 10, lo=-10)  # resta puntos a lotes muy caros
    j = 8 if x.get("in_condominium") else 4
    if "cesión" in t or "cesion" in t or "posesión" in t or "posesion" in t or "sin escritura" in t:
        j -= 5
    if "sobre planos" in t or "en construcción" in t or "preventa" in t or "entrega 20" in t:
        j -= 3
    if not x.get("in_condominium") and ("boquilla" in t or "punta canoa" in t or "tierra baja" in t):
        j -= 3
    if "bajamar" in t or "baja-mar" in t or "dimar" in t:
        j -= 2
    if "escritura" in (x.get("title_status") or "").lower() and "sin" not in (x.get("title_status") or "").lower():
        j += 2
    s["juridico"] = clamp(j)
    u = x.get("utilities") or {}
    s["servicios"] = clamp(sum(2.5 if u.get(k) else (1.0 if u.get(k) is None else 0) for k in ("agua", "alcantarillado", "energia", "gas")))
    m = minutos(x)
    s["desplazamiento"] = clamp((95 - m) / 45 * 10)
    s["mar"] = clamp(5 * bool(x.get("sea_view")) + 5 * bool(x.get("near_sea")))
    s["tamano"] = clamp((area - 150) / 350 * 10) if area else 3
    c = 10 - 1.2 * len(x.get("red_flags") or [])
    if not x.get("listing_date") or x["listing_date"] < "2026-01":
        c -= 3
    s["confiabilidad"] = clamp(c)
    total = sum(s[k] * PESOS[k] / 10 for k in PESOS)
    return round(total, 1), {k: round(v, 1) for k, v in s.items()}, m


def main():
    lotes, vistos = [], set()
    for f in ("lotes_condominios", "lotes_abiertos"):
        for x in json.loads((BASE / "raw" / f"{f}.json").read_text())["listings"]:
            clave = (x["price_cop"], round(x.get("area_m2") or 0))
            if clave in vistos:  # mismo lote reportado por ambos agentes
                continue
            vistos.add(clave)
            total, det, m = puntuar(x)
            u = x.get("utilities") or {}
            lotes.append({
                "id": x["id"], "tipo": "lote", "zona": "Condominio" if x.get("in_condominium") else "Lote abierto",
                "barrio": x.get("condominio") or x.get("barrio"), "sector": x.get("barrio"), "titulo": x.get("title"),
                "url": x.get("url"), "fuente": x.get("source"), "precio_m": round(x["price_cop"] / 1e6, 1),
                "area_m2": x.get("area_m2"), "servicios": [k for k in ("agua", "alcantarillado", "energia", "gas") if u.get(k)],
                "servicios_desconocidos": [k for k in ("agua", "alcantarillado", "energia", "gas") if u.get(k) is None],
                "uso_suelo": x.get("land_use"), "titulo_estado": x.get("title_status"), "admin": x.get("admin_fee_cop"),
                "reglas": x.get("construction_rules"), "distancia_playa_m": x.get("distance_to_beach_m"),
                "vista_mar": x.get("sea_view"), "cerca_mar": x.get("near_sea"), "amenidades_lista": x.get("amenities") or [],
                "lat": x.get("lat"), "lon": x.get("lon"), "precision": x.get("coords_precision"),
                "contacto": x.get("contact_name_or_agency"), "telefono": x.get("contact_phone_public"),
                "fecha_anuncio": x.get("listing_date"), "sobre_presupuesto": x.get("over_budget"),
                "alertas": x.get("red_flags") or [], "notas": x.get("notes"), "minutos_cotecmar": m,
                "puntaje": total, "detalle": det,
            })
    lotes.sort(key=lambda o: -o["puntaje"])
    (BASE / "lotes.json").write_text(json.dumps(lotes, ensure_ascii=False, indent=1), encoding="utf-8")
    L = ["# Ranking de lotes Zona Norte\n", "Pesos " + ", ".join(f"{k} {v}" for k, v in PESOS.items()) + ".\n",
         "| # | Puntaje | Id | Lugar | Precio M | m2 | M/m2 | Alertas |", "|---|---|---|---|---|---|---|---|"]
    for i, o in enumerate(lotes, 1):
        pm = f"{o['precio_m'] / o['area_m2']:.2f}" if o["area_m2"] else "?"
        L.append(f"| {i} | {o['puntaje']} | [{o['id']}]({o['url']}) | {o['barrio']} | {o['precio_m']} | {o['area_m2'] or '?'} | {pm} | {len(o['alertas'])} |")
    (BASE / "ranking_lotes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
