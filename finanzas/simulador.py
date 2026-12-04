"""Simulador financiero para la compra del apartamento en Cartagena.

Uso
    python3 finanzas/simulador.py            genera finanzas/analisis_financiero.md

Todos los supuestos estan en SUPUESTOS. Cambia un valor y vuelve a correrlo.
Valores en millones de pesos (M) salvo que se indique.
"""
from pathlib import Path

SUPUESTOS = {
    "precio_apto": 400.0,          # precio de compra objetivo (escenario conservador)
    "gastos_cierre_pct": 0.03,     # notaria, registro, beneficencia, avaluo, estudio de titulos
    "aporte_mama_prestamo": 100.0, # se le devuelve en julio con la venta del apto actual
    "aporte_mama_propiedad": 50.0,
    "aporte_hermana_propiedad": 50.0,
    "cesantias_caja_honor": 80.0,
    "ingreso_neto_mes": 10.0,
    "hijo_eur_mes": 800,
    "tasa_eur_cop": 4600,          # supuesto, ajustar a la tasa del dia
    "administracion_mes": 0.45,
    "predial_mes": 0.16,           # aprox. 8 por mil sobre avaluo catastral de ~60% del comercial
    "servicios_mes": 0.70,         # energia con aire acondicionado, agua, gas, internet
    "compensacion_rent_anual": 0.06,  # rentabilidad usada para compensar a mama y hermana
    "seguro_vida_mensual_pct": 0.00035,   # sobre saldo de la deuda
    "seguro_hogar_mensual_pct": 0.00015,  # sobre ~80% del precio (valor construccion)
    "arriendo_temporal_mes": 3.0,  # si se arrienda 6 meses antes de comprar
}

TASAS_EA = [0.115, 0.125, 0.135]
PLAZOS_ANOS = [10, 15, 20]


def cuota(monto, tasa_ea, anos):
    r = (1 + tasa_ea) ** (1 / 12) - 1
    n = anos * 12
    return monto * r / (1 - (1 + r) ** -n)


def total_intereses(monto, tasa_ea, anos):
    return cuota(monto, tasa_ea, anos) * anos * 12 - monto


def saldo_despues(monto, tasa_ea, anos, meses):
    r = (1 + tasa_ea) ** (1 / 12) - 1
    c = cuota(monto, tasa_ea, anos)
    return monto * (1 + r) ** meses - c * ((1 + r) ** meses - 1) / r


def fmt(x, dec=2):
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    s = SUPUESTOS
    precio = s["precio_apto"]
    cierre = precio * s["gastos_cierre_pct"]
    recursos_propios = (s["aporte_mama_prestamo"] + s["aporte_mama_propiedad"]
                        + s["aporte_hermana_propiedad"] + s["cesantias_caja_honor"])
    credito = precio + cierre - recursos_propios
    pct_mama = s["aporte_mama_propiedad"] / precio
    pct_hermana = s["aporte_hermana_propiedad"] / precio
    pct_yo = 1 - pct_mama - pct_hermana
    comp_cada = precio * s["compensacion_rent_anual"] / 12 * pct_mama
    hijo = s["hijo_eur_mes"] * s["tasa_eur_cop"] / 1e6
    seguros = credito * s["seguro_vida_mensual_pct"] + precio * 0.8 * s["seguro_hogar_mensual_pct"]

    L = []
    L.append("# Analisis financiero\n")
    L.append("Generado por `finanzas/simulador.py`. Cifras en millones de pesos (M), aproximadas.\n")
    L.append("## Estructura de la compra (escenario conservador)\n")
    L.append("| Concepto | Monto (M) |\n|---|---|")
    L.append(f"| Precio del apartamento | {fmt(precio,1)} |")
    L.append(f"| Gastos de cierre ({s['gastos_cierre_pct']:.0%}) | {fmt(cierre,1)} |")
    L.append(f"| **Total requerido** | **{fmt(precio+cierre,1)}** |")
    L.append(f"| Mama, prestamo puente (se devuelve en julio) | {fmt(s['aporte_mama_prestamo'],1)} |")
    L.append(f"| Mama, propiedad | {fmt(s['aporte_mama_propiedad'],1)} |")
    L.append(f"| Hermana, propiedad | {fmt(s['aporte_hermana_propiedad'],1)} |")
    L.append(f"| Cesantias Caja Honor | {fmt(s['cesantias_caja_honor'],1)} |")
    L.append(f"| **Credito hipotecario** | **{fmt(credito,1)}** |\n")
    L.append(f"Participacion en la propiedad. Tu {pct_yo:.1%}, mama {pct_mama:.1%}, hermana {pct_hermana:.1%}.\n")
    L.append(f"Financiacion sobre el precio {credito/precio:.0%} (los bancos prestan hasta 70% en vivienda no VIS).\n")

    L.append("## Cuota mensual del credito (sin seguros)\n")
    L.append("| Plazo | " + " | ".join(f"{t:.1%} EA" for t in TASAS_EA) + " |")
    L.append("|---|" + "---|" * len(TASAS_EA))
    for p in PLAZOS_ANOS:
        L.append(f"| {p} anos | " + " | ".join(fmt(cuota(credito, t, p)) for t in TASAS_EA) + " |")
    L.append(f"\nSeguros (vida y hogar) suman cerca de {fmt(seguros)} M al mes.\n")
    L.append("## Intereses totales pagados\n")
    L.append("| Plazo | " + " | ".join(f"{t:.1%} EA" for t in TASAS_EA) + " |")
    L.append("|---|" + "---|" * len(TASAS_EA))
    for p in PLAZOS_ANOS:
        L.append(f"| {p} anos | " + " | ".join(fmt(total_intereses(credito, t, p), 1) for t in TASAS_EA) + " |")

    L.append("\n## Compensacion a mama y hermana\n")
    L.append("| Rentabilidad anual | A cada una por mes | Total mensual |\n|---|---|---|")
    for r in (0.05, 0.06, 0.08):
        c = precio * r / 12 * pct_mama
        L.append(f"| {r:.0%} | {fmt(c*1000,0)} mil | {fmt(2*c*1000,0)} mil |")

    L.append("\n## Flujo de caja mensual (12,5% EA)\n")
    L.append("| Concepto | 15 anos | 20 anos |\n|---|---|---|")
    c15 = cuota(credito, 0.125, 15) + seguros
    c20 = cuota(credito, 0.125, 20) + seguros
    fijos = [
        ("Ingreso neto", s["ingreso_neto_mes"]),
        (f"Hijo ({s['hijo_eur_mes']} EUR a {s['tasa_eur_cop']})", -hijo),
        ("Administracion", -s["administracion_mes"]),
        ("Predial", -s["predial_mes"]),
        ("Servicios", -s["servicios_mes"]),
        (f"Compensacion mama y hermana ({s['compensacion_rent_anual']:.0%})", -2 * comp_cada),
    ]
    for nombre, v in fijos:
        L.append(f"| {nombre} | {fmt(v)} | {fmt(v)} |")
    L.append(f"| Cuota mas seguros | {fmt(-c15)} | {fmt(-c20)} |")
    base = sum(v for _, v in fijos)
    L.append(f"| **Disponible para vivir, ahorrar y carro** | **{fmt(base-c15)}** | **{fmt(base-c20)}** |\n")

    L.append("## Opcion arrendar 6 meses y comprar despues de vender\n")
    arr = s["arriendo_temporal_mes"] * 6
    ahorro_cuotas = c20 * 6
    L.append(f"- Costo del arriendo temporal por 6 meses. Cerca de {fmt(arr,1)} M.")
    L.append(f"- Durante esos meses no pagas cuota, administracion ni compensacion, unos {fmt((c20+s['administracion_mes']+s['predial_mes']+2*comp_cada)*6,1)} M.")
    L.append("- Ventaja principal. Ya no necesitas el prestamo puente de 100 M de tu mama, y compras sin afan.")
    L.append("- Riesgo. Los precios pueden subir y pierdes opciones que hoy estan disponibles.\n")

    L.append("## Abono con la venta del apartamento actual (julio)\n")
    L.append("Si la venta deja mas de 100 M despues de devolverle a tu mama, el excedente puede abonarse a capital.\n")
    L.append("| Excedente abonado | Nuevo saldo | Cuota 20 anos a 12,5% |\n|---|---|---|")
    saldo6 = saldo_despues(credito, 0.125, 20, 6)
    for ab in (0, 20, 50, 80):
        ns = max(saldo6 - ab, 0)
        L.append(f"| {ab} M | {fmt(ns,1)} M | {fmt(cuota(ns, 0.125, 19.5) if ns else 0)} M |")

    L.append("\n## Supuestos a verificar\n")
    for k, v in s.items():
        L.append(f"- `{k}` = {v}")
    L.append("- Tasas de 11,5% a 13,5% EA son referencia. Pedir preaprobacion para conocer la real.")
    L.append("- Confirmar con Caja Honor si las cesantias se pueden retirar para una segunda vivienda.")

    out = Path(__file__).parent / "analisis_financiero.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
