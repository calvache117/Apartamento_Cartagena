# Analisis financiero

Generado por `finanzas/simulador.py`. Cifras en millones de pesos (M), aproximadas.

## Estructura de la compra (escenario conservador)

| Concepto | Monto (M) |
|---|---|
| Precio del apartamento | 400,0 |
| Gastos de cierre (3%) | 12,0 |
| **Total requerido** | **412,0** |
| Mama, prestamo puente (se devuelve en julio) | 100,0 |
| Mama, propiedad | 50,0 |
| Hermana, propiedad | 50,0 |
| Cesantias Caja Honor | 80,0 |
| **Credito hipotecario** | **132,0** |

Participacion en la propiedad. Tu 75.0%, mama 12.5%, hermana 12.5%.

Financiacion sobre el precio 33% (los bancos prestan hasta 70% en vivienda no VIS).

## Cuota mensual del credito (sin seguros)

| Plazo | 11.5% EA | 12.5% EA | 13.5% EA |
|---|---|---|---|
| 10 anos | 1,81 | 1,88 | 1,95 |
| 15 anos | 1,49 | 1,57 | 1,65 |
| 20 anos | 1,36 | 1,44 | 1,52 |

Seguros (vida y hogar) suman cerca de 0,09 M al mes.

## Intereses totales pagados

| Plazo | 11.5% EA | 12.5% EA | 13.5% EA |
|---|---|---|---|
| 10 anos | 85,6 | 93,8 | 102,0 |
| 15 anos | 137,1 | 150,7 | 164,4 |
| 20 anos | 193,6 | 213,2 | 233,1 |

## Compensacion a mama y hermana

| Rentabilidad anual | A cada una por mes | Total mensual |
|---|---|---|
| 5% | 208 mil | 417 mil |
| 6% | 250 mil | 500 mil |
| 8% | 333 mil | 667 mil |

## Flujo de caja mensual (12,5% EA)

| Concepto | 15 anos | 20 anos |
|---|---|---|
| Ingreso neto | 10,00 | 10,00 |
| Hijo (800 EUR a 4600) | -3,68 | -3,68 |
| Administracion | -0,45 | -0,45 |
| Predial | -0,16 | -0,16 |
| Servicios | -0,70 | -0,70 |
| Compensacion mama y hermana (6%) | -0,50 | -0,50 |
| Cuota mas seguros | -1,66 | -1,53 |
| **Disponible para vivir, ahorrar y carro** | **2,85** | **2,98** |

## Opcion arrendar 6 meses y comprar despues de vender

- Costo del arriendo temporal por 6 meses. Cerca de 18,0 M.
- Durante esos meses no pagas cuota, administracion ni compensacion, unos 15,9 M.
- Ventaja principal. Ya no necesitas el prestamo puente de 100 M de tu mama, y compras sin afan.
- Riesgo. Los precios pueden subir y pierdes opciones que hoy estan disponibles.

## Abono con la venta del apartamento actual (julio)

Si la venta deja mas de 100 M despues de devolverle a tu mama, el excedente puede abonarse a capital.

| Excedente abonado | Nuevo saldo | Cuota 20 anos a 12,5% |
|---|---|---|
| 0 M | 131,2 M | 1,44 M |
| 20 M | 111,2 M | 1,22 M |
| 50 M | 81,2 M | 0,89 M |
| 80 M | 51,2 M | 0,56 M |

## Supuestos a verificar

- `precio_apto` = 400.0
- `gastos_cierre_pct` = 0.03
- `aporte_mama_prestamo` = 100.0
- `aporte_mama_propiedad` = 50.0
- `aporte_hermana_propiedad` = 50.0
- `cesantias_caja_honor` = 80.0
- `ingreso_neto_mes` = 10.0
- `hijo_eur_mes` = 800
- `tasa_eur_cop` = 4600
- `administracion_mes` = 0.45
- `predial_mes` = 0.16
- `servicios_mes` = 0.7
- `compensacion_rent_anual` = 0.06
- `seguro_vida_mensual_pct` = 0.00035
- `seguro_hogar_mensual_pct` = 0.00015
- `arriendo_temporal_mes` = 3.0
- Tasas de 11,5% a 13,5% EA son referencia. Pedir preaprobacion para conocer la real.
- Confirmar con Caja Honor si las cesantias se pueden retirar para una segunda vivienda.
