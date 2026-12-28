# Brief de actualizacion antes de la feria (2026-12-28)

Contexto. El comprador ira a una feria inmobiliaria en el Museo Naval de Cartagena el 2 y 3 de enero de 2027. Necesita el estudio al dia para saber a que stands ir, que preguntar y que precios esperar.

Leer primero /home/user/apartamento_cartagena/data/verificacion_brief.md (comprador, lecciones legales, ruta OSRM a COTECMAR -75.5076226,10.3264994, limite Peaje Marahuaco).
Datos previos de cada proyecto en /home/user/apartamento_cartagena/data/verificacion/<slug>.json, data/censo/*.json y data/raw/*.json. Los verificados el 7 y 8 de diciembre ya tienen fiducia, licencia y ruta. No repetir ese trabajo: buscar solo lo que CAMBIO o lo que FALTABA.

## Que actualizar por proyecto
1. Precio actual y disponibilidad (anuncios activos, listas de precios de diciembre 2026 o enero 2027, promociones de feria). Comparar con el dato previo.
2. Novedades legales. Licencia nueva, fiducia nueva o confirmada, cambios de promotora, quejas, noticias.
3. Avance de obra o entrega. Fotos fechadas, anuncios de entrega, atrasos.
4. Si el proyecto o su constructora estara en la feria del Museo Naval.
5. Respuesta a las dudas que quedaron abiertas en su archivo de verificacion, si ahora hay datos.
6. Tres a cinco preguntas concretas para hacer en el stand o al vendedor.

## Salida
Un archivo JSON por grupo en /home/user/apartamento_cartagena/data/actualizacion/<grupo>.json:
{"actualizado_el":"2026-12-28","proyectos":[{"slug":"","nombre":"","cambios":[{"campo":"","antes":"","ahora":"","fuente":""}],"precio_actual":"","disponibilidad":"","novedades_legales":"","avance_obra":"","en_feria":"si | no | no encontrado","dudas_resueltas":[],"dudas_abiertas":[],"preguntas_feria":[],"veredicto_actualizado":"recomendable | aceptable_con_verificaciones | riesgoso | descartar","comentario":""}]}

## Reglas
- Nunca inventar. "no encontrado" cuando falte. URL para cada cambio.
- No incluir nombres de personas naturales salvo representantes legales que aparezcan en documentos oficiales publicos.
- No editar archivos de otros agentes. No hacer git commit.
