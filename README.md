# Apartamento Cartagena

Busqueda de apartamento para comprar y vivir en Cartagena.

## Decisiones confirmadas (2026-12-04)

- Objetivo principal comprar para vivir, al menos 4 a 5 anos.
- Plan B arrendar 6 meses desde enero si la compra no alcanza a cerrarse.
- Escenario conservador, precio cerca de 400 M COP mas gastos de cierre. Se planea comprar carro mas adelante.
- Fuentes de dinero. Mama 150 M (100 prestamo puente que se devuelve en julio con la venta del apto actual, 50 como propiedad), hermana 50 M como propiedad, cesantias Caja Honor 80 M, credito hipotecario cerca de 132 M.
- Mama y hermana quedan como copropietarias y pueden firmar la hipoteca. Se les compensa mensualmente segun su participacion.
- Apartamento actual sin hipoteca. Subsidio de vivienda ya usado.
- Solo entrega inmediata, usado o nuevo. Minimo 1 parqueadero. Deseable vista o cercania al mar, piscina, gimnasio cerca.
- Trabajo en COTECMAR, planta Mamonal.

## Zonas de busqueda

1. Manga
2. Crespo, Marbella, El Cabrero
3. Zona Norte (Serena del Mar, Barcelona de Indias, Morros, Cielo Mar). Por la Variante, 40 a 50 min a Mamonal.
4. El Bosque, Alto Bosque, Ceballos
5. Oriente (Parque Heredia) y Turbaco

## Estructura

- `finanzas/simulador.py` simulador de credito y flujo de caja. Genera `finanzas/analisis_financiero.md`.
- `data/raw/` resultados de los agentes de busqueda por zona.
- `data/` consolidado de opciones, puntuacion y registro de contactos.

## Mapa y registro de contactos

https://claude.ai/artifact/S7R4m32FbChGFneYSC6u8i (privado, en tu cuenta de claude.ai)

El estado, mi puntaje, comentarios y contactos se guardan en la base de datos del mapa, no en este repositorio. `mapa/index.html` es el codigo fuente de la pagina.

## Cambio de plan (2026-12-05)

- El lote en condominio de la Zona Norte reemplaza la compra del apartamento. Casa de 2 plantas.
- Se arrienda 1 año o mas mientras se compra el lote, se tramita la licencia y se construye.
- Desplazamiento de 40 a 50 min a Mamonal es aceptable (los agentes estiman 50 a 65 min desde Serena del Mar, falta medirlo).
- Idea de financiacion. Mama (y hermana) pagan el lote, el lote queda a nombre propio, el credito de construccion lo toma el, y se suma la venta del apto actual y las cesantias.
- `finanzas/simulador_lote.py` compara tamanos de casa, credito y cuotas. `data/puntuar_lotes.py` puntua los lotes.

## Informe final de decision (2026-12-07)

https://claude.ai/artifact/Av8djVFeoCLLwMUwpuvghM (fuente en `informe/index.html`)

Conclusion. Las preventas de la Zona Norte casi no tienen fiducia. Lo mas seguro es casa usada en Doral Cartagena (545 a 600 M) o el lote de reventa en Brisas de Cartagena (200 M por 500 m2, unico con trayecto dentro del limite).
