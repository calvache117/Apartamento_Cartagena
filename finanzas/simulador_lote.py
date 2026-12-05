"""Escenario lote en condominio + construccion de casa de 2 plantas.

Uso   python3 finanzas/simulador_lote.py   genera finanzas/analisis_lote.md
Cifras en millones de pesos (M). Supuestos editables en S.
"""
from pathlib import Path

S = {
    "precio_lote": 200.0,          # lote en condominio Zona Norte (Serena del Mar, Szenza, Club del Nogal)
    "cierre_lote_pct": 0.03,
    "costo_m2": 3.0,               # Cartagena, acabados medios, 2,7 a 3,6 M/m2
    "extras_pct": 0.30,            # disenos, licencia, delineacion, servicios, interventoria, imprevistos
    "aporte_mama_lote": 150.0,
    "aporte_hermana_lote": 50.0,
    "cesantias": 80.0,
    "arriendo_mes": 3.0,
    "meses_arriendo": 20,          # 14 a 22 meses desde comprar el lote hasta mudarse
    "excedente_venta_apto": 0.0,   # lo que quede de la venta del apto actual despues de pagar a mama (DATO FALTANTE)
}
TASAS = {"Caja Honor 9,0%": 0.09, "FNA 12,4%": 0.124, "Bancos 15,5%": 0.155}
AREAS = [70, 90, 110, 130]


def cuota(monto, tasa, anos=20):
    r = (1 + tasa) ** (1 / 12) - 1
    return monto * r / (1 - (1 + r) ** (-anos * 12))


def f(x, d=0):
    return f"{x:,.{d}f}".replace(",", ".")


def main():
    s = S
    lote_total = s["precio_lote"] * (1 + s["cierre_lote_pct"])
    aporte_lote = s["aporte_mama_lote"] + s["aporte_hermana_lote"]
    sobrante_lote = aporte_lote - lote_total
    L = ["# Escenario lote + construccion\n",
         "Generado por `finanzas/simulador_lote.py`. Cifras en millones de pesos (M), aproximadas.\n",
         "## Etapa 1, compra del lote (ahora)\n",
         "| Concepto | M |", "|---|---|",
         f"| Lote | {f(s['precio_lote'])} |", f"| Gastos de cierre | {f(lote_total - s['precio_lote'], 1)} |",
         f"| Aporte mama + hermana | {f(aporte_lote)} |", f"| Sobrante para la construccion | {f(sobrante_lote, 1)} |\n",
         "## Etapa 2, construccion de casa de 2 plantas\n",
         f"Costo por m2 {s['costo_m2']} M mas {s['extras_pct']:.0%} de extras. Recursos propios para construir: cesantias {f(s['cesantias'])} M, "
         f"sobrante del lote {f(sobrante_lote, 1)} M, excedente de la venta del apto {f(s['excedente_venta_apto'])} M.\n",
         "| Casa | Costo construccion | Total con lote | Credito necesario | " + " | ".join(f"Cuota {k}" for k in TASAS) + " |",
         "|---|---|---|---|" + "---|" * len(TASAS)]
    propios = s["cesantias"] + sobrante_lote + s["excedente_venta_apto"]
    for a in AREAS:
        c = a * s["costo_m2"] * (1 + s["extras_pct"])
        cred = max(c - propios, 0)
        L.append(f"| {a} m2 | {f(c)} | {f(c + lote_total)} | {f(cred)} | " + " | ".join(f(cuota(cred, t), 2) for t in TASAS.values()) + " |")
    arr = s["arriendo_mes"] * s["meses_arriendo"]
    L += ["\nCuotas a 20 anos, sin seguros. Los bancos prestan hasta 70% del valor de lote mas casa.\n",
          "## Costo oculto, el arriendo mientras se construye\n",
          f"{s['meses_arriendo']} meses a {f(s['arriendo_mes'])} M son cerca de **{f(arr)} M** que no se recuperan. "
          "Ademas, durante la obra se pagan intereses del credito de construccion al mismo tiempo que el arriendo.\n",
          "## Comparacion con el apartamento\n",
          "| | Apartamento (escenario A) | Lote + casa 90 m2 |", "|---|---|---|",
          f"| Inversion total | 412 M | {f(90 * s['costo_m2'] * (1 + s['extras_pct']) + lote_total + arr)} M incluyendo arriendo |",
          "| Mudanza | 2 a 3 meses | 14 a 22 meses |",
          "| Riesgo | Bajo | Sobrecostos, licencia, escritura, contratista |",
          "| Ventaja | Rapido y liquido | Casa a la medida, mas espacio, posible mayor valorizacion |"]
    out = Path(__file__).parent / "analisis_lote.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
