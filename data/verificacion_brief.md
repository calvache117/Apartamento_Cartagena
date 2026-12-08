# Brief de verificacion de proyectos (2026-12-07)

## Comprador
- Militar activo de la Armada, trabaja en COTECMAR planta Mamonal. Coordenada de referencia OSM 10.3264994, -75.5076226 (Cotecmar, Mamonal, Cartagena).
- Busca casa o lote en condominio cerrado en la Zona Norte de Cartagena para casa de 2 pisos, o apartamento con posibilidad de renta corta en vacaciones.
- Presupuesto total 480 a 620 M COP. Lote ideal ~200 a 250 M pagado con dinero familiar. Credito de construccion o hipotecario posterior (Caja Honor 9% EA, FNA ~12,4%). Cesantias Caja Honor ~80 M, que exigen uso de VIVIENDA y titulo a su nombre.
- Trayecto aceptable 40 a 50 min.
- Tiene muy poco tiempo. Quiere que se averigue TODO lo posible para no tener que hacerlo el.

## Lecciones previas
Varios proyectos de lotes de la Zona Norte (Altorena, Veranorte, Vantto, LOOM) venden sobre planos con pago directo a promotoras nuevas, sin fiducia y sin licencia propia. Altorena solo tiene licencia de parcelacion del macrolote La Reserva (Curaduria 2, Res. 0392 de 7-nov-2025, Colinas San Simeon S.A.S. NIT 900.076.482-8). San Martin Group S.A.S. (NIT 901.248.303) construye Altorena y Veranorte. Patrimofy comercializa LOOM, Luwana y Palma de Mallorca (Promotora Rubik S.A.S. NIT 901820324, micro, 2024). Coletta & Fazzi comercializa Windsor Villas y Le Perle.

## Que verificar en cada proyecto
1. Promotora y constructora: razon social, NIT, fecha de constitucion, tamano, representante legal (RUES, einforma, La Republica empresas, datacredito empresas, pie de pagina, politicas de privacidad, terminos, metadatos de PDF).
2. Historial: proyectos entregados con escritura, atrasos, quejas, demandas, resenas en Google Maps / redes / foros / El Universal.
3. Fiducia: nombre de la fiduciaria, tipo (encargo fiduciario, patrimonio autonomo), a donde van los pagos.
4. Licencias: numero de licencia de urbanismo / parcelacion / construccion, curaduria, fecha y vigencia. Clase de suelo (urbano, expansion, suburbano, rural) y uso (vivienda vs turistico/hotelero).
5. Terreno: propietario, gravamenes si hay datos publicos.
6. Producto: tipologias, areas (lote, construida, terrazas), habitaciones, banos, precio exacto con fecha, plan de pago completo, que incluye el precio (acabados, cocina, piscina, parqueadero).
7. Reglas de construccion (para lotes): pisos, area minima y maxima, aislamientos, plazo para construir, arquitecto propio o disenos aprobados, constructor obligatorio.
8. Estado de obra y fecha de entrega oficial; avance real (fotos fechadas, noticias, imagenes recientes).
9. Servicios publicos: agua (Aguas de Cartagena o carrotanque), alcantarillado, energia (Afinia), gas, vias.
10. Administracion mensual, zonas comunes, distancia real al mar.
11. Renta corta: permitida o no en reglamento de PH, operador obligatorio y comision.
12. Ubicacion exacta: coordenadas del proyecto (Google Maps place, mapa del sitio web, OSM). Calcular la ruta en auto hasta COTECMAR con OSRM:
    curl "https://router.project-osrm.org/route/v1/driving/LON1,LAT1;-75.5076226,10.3264994?overview=false"
    Reportar distancia (km) y duracion sin trafico (min). Estimar hora pico (6:00 a 7:30 am) multiplicando por 1,3 a 1,6 y explicar el supuesto. Si hay datos publicos de trafico (Google Maps tipico, noticias de la Variante, Perimetral, Av. Pedro de Heredia) usarlos.

## Reglas
- Nunca inventar datos. Marcar "no encontrado" y decir donde se busco.
- Citar la URL de cada dato. Varios sitios bloquean bots; usar busqueda y fragmentos, y seguir.
- Leer el archivo justo antes de escribir, cambiar solo la entrada del proyecto, mantener JSON valido con indentacion de 2 espacios.
- No hacer git commit.

## Fase 2 del censo (2026-12-08)
Limite geografico confirmado: Peaje Marahuaco (OSM node 60098193, 10.5745, -75.4507, ~Km 16 Via al Mar). Trayecto aceptable hasta ~1 hora.
Los datos base de cada proyecto estan en /home/user/apartamento_cartagena/data/censo/*.json (buscar por slug) y en data/raw/proyectos_comparados.json.

Salida de la verificacion. Un archivo por proyecto en /home/user/apartamento_cartagena/data/verificacion/<slug>.json con:
{
 "slug": "", "nombre": "", "verificado_el": "2026-12-08",
 "puntos": { "1_promotora": {"hallazgo": "", "fuentes": []}, "...": "uno por cada uno de los 12 puntos" },
 "rubrica": {
   "fiducia": "si_nombrada | dice_tener_sin_nombre | no | no_encontrado",
   "licencia": "numero_verificado | mencionada_sin_numero | solo_macrolote | no_encontrado",
   "estado": "entregado | terminado | en_construccion | sobre_planos | preventa",
   "escritura": "inmediata | a_la_entrega | incierta",
   "constructor_trayectoria": "grande_con_entregas | mediana_con_entregas | nueva_o_desconocida",
   "servicios": "acueducto_y_alcantarillado | parcial_o_alternativo | no_encontrado",
   "uso": "vivienda | turistico | mixto | no_encontrado",
   "renta_corta": "permitida_en_reglamento | anunciada | prohibida | no_encontrado",
   "precio_confirmado_cop": null, "area_m2": null, "precio_m2_cop": null, "administracion_cop": null,
   "ruta_km": null, "ruta_min_sin_trafico": null
 },
 "alertas": [], "dudas_para_el_comprador": [],
 "veredicto": "recomendable | aceptable_con_verificaciones | riesgoso | descartar",
 "resumen": "3 lineas"
}
