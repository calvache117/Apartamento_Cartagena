# Brief: arriendo en Parque Heredia (31 dic 2026)

## Qué busca el comprador
- Arriendo (no compra) de vivienda para vivir, a partir de enero de 2027, plazo 6 a 12 meses o más.
- Barrio: **Parque Heredia** (Cartagena) únicamente. Incluir los conjuntos dentro de Parque Heredia y los que los portales rotulan como Parque Heredia. Si un anuncio está en el borde (barrio vecino), incluirlo solo marcado como "borde" y con la distancia al conjunto.
- Canon objetivo hasta 1.700.000 COP. Tope absoluto 1.900.000 COP **con administración incluida**. Si el canon no incluye administración, sumar la administración y descartar si el total pasa de 1.900.000. Si no se sabe la administración, anotarlo como duda.
- Mínimo 2 habitaciones.
- Parqueadero obligatorio (privado o comunal asignado). Anotar cuál.
- Trabaja en COTECMAR, planta Mamonal (lat 10.3264994, lon -75.5076226). Calcular la ruta con OSRM:
  `curl -s "https://router.project-osrm.org/route/v1/driving/LON,LAT;-75.5076226,10.3264994?overview=false"` y estimar hora pico ×1.3 a 1.6.

## Fuentes
Fincaraiz, Metrocuadrado, Ciencuadras, Properati, Mercado Libre Inmuebles, Clasificados El Universal, OLX si existe, y webs de inmobiliarias locales de Cartagena (Araújo y Segovia, Inmobiliaria Cartagena, Habitar Caribe, Asesorar, Inmobiliaria Bolívar, Corredores, etc.).
Si una página bloquea WebFetch, se puede usar el Chromium preinstalado con Playwright en modo headless (`require('playwright')`, `chromium.launch()`) solo para leer páginas públicas de anuncios. No iniciar sesión en ningún sitio, no enviar formularios ni contactar anunciantes.

## Reglas
- Solo anuncios activos y publicados o actualizados en los últimos ~90 días. Anotar fecha.
- Guardar la URL exacta de cada anuncio. No inventar datos: si falta, "no indicado".
- No guardar nombres de personas naturales (anunciantes particulares). Inmobiliarias sí. Teléfonos públicos del anuncio sí.
- No editar archivos de otros agentes ni hacer git commit.

## Salida
JSON válido en `data/arriendo_heredia/<grupo>.json`:
```
{"generado":"2026-12-31","fuentes_revisadas":[{"fuente":"","resultado":""}],
 "anuncios":[{"id":"","titulo":"","conjunto":"","barrio":"","borde":false,"url":"","fuente":"",
  "canon":0,"administracion":0,"admin_incluida":true|false|null,"total_mes":0,
  "habitaciones":0,"banos":0,"area_m2":0,"piso":"","ascensor":null,"parqueadero":"",
  "amoblado":null,"piscina":null,"estrato":null,"plazo_minimo":"","disponible_desde":"",
  "publicado":"","inmobiliaria":"","telefono":"","lat":null,"lon":null,
  "ruta_km":null,"ruta_min_libre":null,"ruta_min_pico":"",
  "pros":[],"contras":[],"dudas":[],"puntaje":0}]}
```
Puntaje 0 a 100: precio total (35), cumple requisitos sin dudas (25), estado y área (15), ruta a COTECMAR (15), seguridad del conjunto y amenidades (10).
Al final, en el mensaje de retorno: cuántos anuncios encontraste, cuántos cumplen todo, los 5 mejores con URL, y qué fuentes no pudiste leer.
