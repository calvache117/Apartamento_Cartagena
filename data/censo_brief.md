# Brief del censo de proyectos Zona Norte (2026-12-08)

## Objetivo
Construir el inventario COMPLETO de proyectos de vivienda de la Zona Norte de Cartagena, para que el comprador los conozca todos y deje de preguntar uno por uno al ver publicidad. Luego se hara la verificacion legal profunda y una vista de tarjetas tipo red social con fotos.

## Comprador
Leer tambien /home/user/apartamento_cartagena/data/verificacion_brief.md (contexto, lecciones legales, ruta OSRM a COTECMAR).
Acepta en la Zona Norte cualquiera de estos tipos: lote para construir, casa construida, apartamento construido, apartamento sobre planos o de proxima entrega.
Presupuesto base 480 a 620 M COP, podria extenderse. Incluir proyectos de cualquier precio, pero marcar los que superan 800 M.
Trayecto aceptable hasta ~1 hora. Limite geografico: no pasar del primer PEAJE de la Via al Mar (Ruta 90A) al norte de Cartagena. Lo que quede despues del peaje se lista pero se marca "fuera_de_limite".

## Zona a cubrir
Desde La Boquilla / Cielo Mar / Morros hacia el norte por el Anillo Vial y la Via al Mar hasta el peaje, incluyendo Serena del Mar, Manzanillo del Mar, Barcelona de Indias, Karibana, Punta Canoa, Azul de Arenas, Ruta 90 / Via 90A, Pontezuela, Bayunca, Tierra Baja, Arroyo de Piedra si esta antes del peaje, y la transversal Via al Mar a la Cordialidad.

## Ya conocidos (no repetir el trabajo, solo completar fotos y faltantes)
/home/user/apartamento_cartagena/data/raw/proyectos_comparados.json (22 proyectos), lotes_condominios.json, lotes_abiertos.json, lotes_verificados.json, reventa_entregados.json, zona_norte.json. Marcar "ya_en_base": true cuando el proyecto ya este alli.

## Salida por proyecto (JSON)
{
 "slug": "nombre-en-minusculas-con-guiones",
 "nombre": "", "variantes_nombre": [],
 "tipo": "lote | casa | apto_planos | apto_terminado | mixto",
 "desarrollador": "", "promotora": "", "constructora": "", "nit": null,
 "macroproyecto": "Serena del Mar | Barcelona de Indias | La Reserva | Azul de Arenas | Karibana | ninguno | ...",
 "ubicacion": "", "lat": null, "lon": null, "fuente_coordenadas": "",
 "antes_del_peaje": true,
 "estado": "preventa | sobre planos | en construccion | terminado | entregado | reventa",
 "entrega": "", "lanzamiento": "",
 "unidades_total": null,
 "precio_desde_cop": null, "precio_hasta_cop": null, "fecha_precio": "",
 "area_desde_m2": null, "area_hasta_m2": null, "precio_m2_cop": null,
 "habitaciones": "", "tipologias": [],
 "forma_pago": "",
 "fiducia": "nombre o 'no' o 'no encontrado'",
 "licencia": "numero/curaduria o 'no encontrado'",
 "amenidades": [], "distancia_mar": "",
 "renta_corta": "si | no | no encontrado",
 "administracion_cop": null,
 "sitio_web": "", "instagram": "", "fuentes": [],
 "ruta_cotecmar": {"km": null, "min_sin_trafico": null, "min_hora_pico_estimado": ""},
 "alertas": [], "dudas": [],
 "imagenes": [{"archivo": "assets/proyectos/<slug>/logo.png", "tipo": "logo | fachada | villa | edificio | entrada | zona_comun | render | plano", "url_origen": "", "descripcion": ""}],
 "ya_en_base": false
}

## Imagenes
- Por proyecto: el logo si existe, y de 2 a 5 fotos iconicas (fachada del edificio o villa, entrada, zona comun; para lotes la entrada o una zona comun o el masterplan).
- Fuentes: sitio oficial del proyecto o constructora primero, luego portales (fincaraiz, metrocuadrado, lahaus, ciencuadras) y snippets de redes.
- Descargar con curl a /home/user/apartamento_cartagena/assets/proyectos/<slug>/ . Usar nombres logo.<ext>, foto1.jpg, foto2.jpg...
- Reducir cada foto a maximo 1200 px de ancho, JPEG calidad 80, con: python3 -I -c "from PIL import Image;import sys;im=Image.open(sys.argv[1]).convert('RGB');im.thumbnail((1200,1200));im.save(sys.argv[2],'JPEG',quality=80)" ENTRADA SALIDA
  Mantener logos en PNG o SVG tal cual si pesan menos de 300 KB.
- Verificar que cada archivo descargado sea una imagen real (python3 -I -c "from PIL import Image;Image.open(p).verify()"). Borrar los que no lo sean.
- Guardar url_origen de cada imagen. No inventar ni generar imagenes.

## Reglas
- Nunca inventar datos. "no encontrado" cuando falte. Citar URLs.
- Coordenadas reales (Google Maps place, mapa del portal, OSM) y ruta OSRM a COTECMAR:
  curl -s "https://router.project-osrm.org/route/v1/driving/LON,LAT;-75.5076226,10.3264994?overview=false"
- No hacer git commit. No editar archivos de otros agentes.
