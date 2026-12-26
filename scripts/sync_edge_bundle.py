"""
Sincroniza todo el motor pedagógico Python (`app/curriculum.py`, `app/ollama_service.py`, `app/docx_service.py`)
y los archivos estáticos (`static/`, plantilla `.docx`, `jszip.min.js`) hacia Cloudflare Pages (`functions/` y ` index.html` / `static/`).
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.curriculum import COMPETENCIAS_INICIAL, list_competencias_summary
from app.docx_service import get_default_template_path, parse_eda_docx
import app.ollama_service as osrv


def extract_comp_templates():
    """Extrae las 4 variantes base de cada una de las 10 competencias usando marcadores __TITULO__, __PROYECTO__, __EDAD__."""
    templates = {}
    for comp in COMPETENCIAS_INICIAL:
        cid = comp["id"]
        templates[cid] = []
        for v in range(4):
            res = osrv._instant_pedagogical_fields(
                titulo="__TITULO__",
                taller="",
                edad="__EDAD__",
                nombre_proyecto="__PROYECTO__",
                chosen_comp=comp,
                variant=v,
            )
            templates[cid].append({
                "prop": res["prop"],
                "des": res["des"],
                "crit": res["crit"],
                "evid": res["evid"],
                "preg": res["preg"],
                "act": res["act"],
                "rec": res["rec"],
            })
    return templates


def build_edge_engine():
    tpl_path = get_default_template_path()
    default_template = parse_eda_docx(tpl_path.read_bytes())
    default_template["filename"] = tpl_path.name

    comp_templates = extract_comp_templates()
    comp_summary = list_competencias_summary()

    functions_dir = ROOT / "functions"
    functions_dir.mkdir(exist_ok=True)
    (functions_dir / "api" / "generate").mkdir(parents=True, exist_ok=True)
    (functions_dir / "api" / "template").mkdir(parents=True, exist_ok=True)
    (functions_dir / "api" / "export").mkdir(parents=True, exist_ok=True)

    engine_js = f"""// Auto-generado desde app/curriculum.py y app/ollama_service.py
// Motor Pedagógico IA MINEDU (Cloudflare Pages Edge Runtime)

export const COMPETENCIAS_INICIAL = {json.dumps(COMPETENCIAS_INICIAL, ensure_ascii=False, indent=2)};

export const COMPETENCIAS_SUMMARY = {json.dumps(comp_summary, ensure_ascii=False, indent=2)};

export const DEFAULT_TEMPLATE_PARSED = {json.dumps(default_template, ensure_ascii=False, indent=2)};

export const COMP_TEMPLATES = {json.dumps(comp_templates, ensure_ascii=False, indent=2)};

export function normText(text) {{
  return String(text || "")
    .normalize("NFD")
    .replace(/[\\u0300-\\u036f]/g, "")
    .toLowerCase();
}}

export function getCompetenciaById(compId) {{
  if (!compId) return null;
  const clean = String(compId).trim();
  return COMPETENCIAS_INICIAL.find((c) => c.id === clean) || null;
}}

export function inferCompetencia(titulo, taller = "", hintId = null) {{
  if (hintId) {{
    const found = getCompetenciaById(hintId);
    if (found) return found;
  }}
  const tTitle = normText(titulo);
  const tTaller = normText(taller);
  let best = COMPETENCIAS_INICIAL[0];
  let bestScore = -1;

  for (const comp of COMPETENCIAS_INICIAL) {{
    let score = 0;
    for (const kw of comp.keywords || []) {{
      const nkw = normText(kw);
      const weight = kw.includes(" ") ? 2 : 1;
      if (tTitle.includes(nkw)) {{
        score += weight * 3;
      }} else if (tTaller.includes(nkw)) {{
        score += weight;
      }}
    }}
    if (score > bestScore) {{
      bestScore = score;
      best = comp;
    }}
  }}
  return best;
}}

export function contextualMomentsForTitle(titulo, nombreProyecto, compId, variant = 0) {{
  const t = String(titulo || "").trim();
  const tl = normText(t);
  const proy = String(nombreProyecto || "nuestro proyecto").trim();
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;
  const hasAny = (arr) => arr.some((k) => tl.includes(normText(k)));

  if (hasAny(["iniciamos", "planificamos", "proyecto", "aventura", "elegimos", "negociacion"])) {{
    const mots = [
      `La docente presenta un 'Cofre de Ideas' con láminas y un cartel en blanco de «${{proy}}», cantando una canción corta para despertar el interés sobre «${{t}}».`,
      `El títere 'Curiosín' llega con una pizarra mágica y fotografías de actividades divertidas para conversar sobre lo que haremos en «${{t}}».`,
      `Desplegamos un papelote colorido con signos de interrogación y pistas visuales que invitan a los niños a proponer ideas en «${{t}}».`,
      `Entonamos una rima de bienvenida con pandereta y abrimos un sobre gigante con imágenes disparadoras sobre «${{t}}».`
    ];
    const sabs = [
      `En asamblea preguntamos: ¿De qué tratará nuestro proyecto «${{proy}}»? ¿Qué actividades les gustaría realizar en «${{t}}»?`,
      `Conversamos en semicírculo: ¿Qué sabemos sobre «${{t}}»? ¿Cómo nos organizaremos para aprender y jugar todos juntos?`,
      `Con la dinámica de la pelota preguntona dialogamos: ¿Qué queremos descubrir esta semana en «${{t}}»?`,
      `Observando las láminas preguntamos: ¿Por qué será divertido «${{t}}»? ¿Qué materiales del aula necesitaremos?`
    ];
    const acts = [
      `1) Asamblea de planificación: Dialogamos sobre nuestras propuestas para «${{t}}» escuchando a cada compañero. 2) Cuadro planificador: Los niños dictan a la docente qué haremos, cómo lo haremos y qué necesitaremos en un papelote. 3) Dibujo de compromiso: Cada niño dibuja la actividad que más le ilusiona realizar y la pega en el mural.`,
      `1) Lluvia de ideas: Expresamos libremente nuestras opiniones y curiosidades sobre «${{t}}». 2) Elección democrática: Votamos con caritas felices o stickers para organizar las actividades del proyecto «${{proy}}». 3) Cartel grupal: Decoramos con nuestras huellas y dibujos el cartel inaugurador del proyecto.`,
      `1) Diálogo con tarjetas: Exploramos imágenes de juegos, cuentos y experimentos vinculados a «${{t}}». 2) Registro colectivo: Construimos juntos nuestro organizador visual anotando los aportes de los niños. 3) Socialización: Leemos en voz alta lo planificado y dibujamos nuestra idea favorita.`,
      `1) Rueda de propuestas: Usamos el micrófono mágico para que cada niño proponga una actividad en «${{t}}». 2) Mapa del proyecto: Armamos en la pizarra la ruta de aprendizaje con dibujos y palabras clave. 3) Expresión gráfica: Pintamos un banderín personal para decorar el mural de «${{proy}}».`
    ];
    const cies = [
      `En asamblea revisamos nuestro cuadro planificador: ¿Qué acordamos hoy en «${{t}}»? ¿Cómo nos sentimos al proponer nuestras ideas? Nos felicitamos con un fuerte aplauso.`,
      `Frente al mural comentamos: ¿Qué actividad de «${{t}}» les entusiasma más? ¿Escuchamos con respeto a nuestros amigos? Celebramos el inicio del proyecto.`,
      `Con el dado preguntón reflexionamos: ¿Qué planificamos hoy?, ¿Cómo participamos todos juntos? La docente valora cada aporte con afecto.`,
      `Observamos nuestros dibujos y dialogamos: ¿Para qué nos servirá lo que organizamos hoy en «${{t}}»? Nos despedimos cantando con alegría.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (hasAny(["cuento", "historia", "leemos", "lectura", "afiche", "cartel", "fabula", "relato", "imagenes"])) {{
    const mots = [
      `La docente muestra un sobre misterioso que cubre la portada ilustrada de «${{t}}», acompañando con sonido de campanitas para despertar la curiosidad.`,
      `Abrimos el teatrino Kamishibai del aula con una cortina mágica para descubrir a los personajes de «${{t}}».`,
      `Un títere lector llega con una lupa gigante invitando a los niños a buscar pistas en las ilustraciones de «${{t}}».`,
      `Nos sentamos en la alfombra de lectura y descubrimos una caja literaria con siluetas de los personajes de «${{t}}».`
    ];
    const sabs = [
      `Observando las imágenes preguntamos: ¿Quiénes aparecen aquí? ¿De qué creen que tratará «${{t}}»?`,
      `Dialogamos antes de leer: ¿Qué observan en la portada de «${{t}}»? ¿Qué creen que pasará con los personajes?`,
      `Preguntamos al grupo: ¿Alguna vez han visto o escuchado algo parecido a «${{t}}»? Anotamos sus hipótesis en la pizarra.`,
      `Conversamos con curiosidad: ¿Qué mensaje nos traerá hoy «${{t}}»? ¿Cómo creen que terminará la historia?`
    ];
    const acts = [
      `1) Antes de la lectura: Observamos las ilustraciones de «${{t}}» y formulamos predicciones sobre el contenido. 2) Durante la lectura: Escuchamos el relato con entonación expresiva, haciendo pausas breves para comentar qué sucede en cada escena. 3) Después de la lectura: Ordenamos tarjetas secuenciales de la historia y dibujamos la parte que más nos gustó.`,
      `1) Exploración del texto: Identificamos imágenes y palabras clave en «${{t}}». 2) Lectura compartida: Seguimos la lectura con apoyo de láminas grandes, comprobando si nuestras hipótesis se cumplieron. 3) Expresión gráfica: Modelamos o dibujamos a nuestro personaje favorito y explicamos su enseñanza.`,
      `1) Anticipación: Describimos los detalles visuales de «${{t}}» en semicírculo. 2) Lectura interactiva: Participamos imitando gestos y sonidos de la historia mientras la docente guía la lectura. 3) Comprensión: Respondemos preguntas sobre lo leído y plasmamos el mensaje principal en una hoja.`,
      `1) Pistas visuales: Descubrimos los personajes y escenarios de «${{t}}». 2) Momento lector: Leemos juntos el texto iconoverbal señalando cada imagen con entusiasmo. 3) Reconstrucción: Con nuestras propias palabras narramos lo ocurrido y coloreamos la escena final.`
    ];
    const cies = [
      `En asamblea reflexionamos: ¿De qué trató «${{t}}»? ¿Qué enseñanza nos dejó hoy y cuál fue su parte favorita?`,
      `Compartimos nuestros dibujos de la lectura y dialogamos: ¿Qué aprendimos con «${{t}}»? ¿Cómo nos sentimos al escuchar el relato?`,
      `Con tarjetas de los personajes comentamos: ¿Qué fue lo que más nos gustó de «${{t}}»? Felicitamos la escucha atenta de todos.`,
      `En ronda literaria respondemos: ¿Se cumplieron nuestras ideas iniciales sobre «${{t}}»? ¿A quién le contaremos esta historia en casa?`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (hasAny(["escribimos", "creamos un cuento", "tarjeta", "carta", "invitacion", "vocal", "nombre", "nota", "mensaje"])) {{
    const mots = [
      `La docente presenta un 'Buzón Mágico' con sobres de colores, letras grandes y plumones brillantes para elaborar juntos «${{t}}».`,
      `Sacamos el 'Dado Cuentacuentos' con figuras de personajes y lugares para inspirar nuestra creación en «${{t}}».`,
      `Un títere cartero visita el salón pidiendo ayuda a los niños para escribir y decorar «${{t}}».`,
      `Mostramos una maleta con letras móviles, carteles y plantillas decoradas para trabajar «${{t}}».`
    ];
    const sabs = [
      `Preguntamos en asamblea: ¿Para quién elaboraremos «${{t}}»? ¿Qué mensaje o historia queremos comunicar?`,
      `Conversamos: ¿Cómo podemos escribir o dibujar nuestras ideas en «${{t}}»? ¿Qué letras o trazos conocemos?`,
      `Dialogamos en grupo: ¿Qué necesitamos decir en «${{t}}» para que todos nos entiendan?`,
      `Observando los ejemplos preguntamos: ¿Alguna vez han hecho algo como «${{t}}»? ¿Cómo empezaremos hoy?`
    ];
    const acts = [
      `1) Planificación: Acordamos en un cuadro sencillo qué vamos a escribir en «${{t}}», para quién y con qué propósito. 2) Textualización: Los niños dictan sus ideas a la docente y escriben a su manera con trazos, grafismos o letras acompañados de dibujos. 3) Revisión y publicación: Leemos juntos nuestra producción, la decoramos y la exhibimos en el mural.`,
      `1) Lluvia de ideas: Elegimos el mensaje o personajes principales para «${{t}}». 2) Escritura espontánea: Cada niño diseña su hoja usando grafismos propios, letras móviles y colores, firmando con su nombre. 3) Socialización: Compartimos con nuestros amigos lo que escribimos en nuestra creación.`,
      `1) Organización del texto: Dialogamos sobre las partes que tendrá «${{t}}». 2) Producción creativa: Elaboramos el texto en papelote mediante dictado a la docente y plasmamos nuestros trazos y dibujos individuales. 3) Presentación: Colocamos nuestros trabajos terminados en la pizarra para leerlos en grupo.`,
      `1) Exploración sensorial: Practicamos trazos y letras clave en el aire y en bandejas para «${{t}}». 2) Elaboración: Escribimos a nuestra manera y decoramos con creatividad nuestro trabajo de «${{t}}». 3) Lectura grupal: Mostramos con orgullo el mensaje creado a toda la clase.`
    ];
    const cies = [
      `Observamos nuestras producciones y reflexionamos: ¿Qué escribimos hoy en «${{t}}»? ¿Para quién lo hicimos y cómo nos quedó?`,
      `En asamblea comentamos: ¿Cómo logramos crear «${{t}}»? ¿Qué fue lo que más nos gustó dibujar o escribir hoy?`,
      `Leemos juntos el mural final y preguntamos: ¿Qué aprendimos al elaborar «${{t}}»? Celebramos el esfuerzo de cada pequeño autor.`,
      `En semicírculo compartimos: ¿Cómo nos sentimos al expresar nuestras ideas por escrito en «${{t}}»? Nos damos un aplauso cariñoso.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (hasAny(["palmada", "silaba", "sonido", "rima", "adivinanza", "trabalengua", "cancion", "palabra"])) {{
    const mots = [
      `La docente saca de una caja musical tarjetas ilustradas y una pandereta para jugar con el ritmo de las palabras en «${{t}}».`,
      `Presentamos una ruleta colorida de imágenes y un micrófono de juguete para divertirnos con «${{t}}».`,
      `Un títere cantor nos enseña un juego de palmas y voces con objetos reales del salón para iniciar «${{t}}».`,
      `Mostramos un televisor de cartón con láminas grandes que van pasando al compás de palmadas para «${{t}}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué figuras vemos en las tarjetas? ¿Cómo suenan estas palabras si las decimos con palmadas en «${{t}}»?`,
      `Dialogamos en ronda: ¿Qué palabras conocemos sobre este tema? ¿Cuáles suenan cortas o largas en «${{t}}»?`,
      `Conversamos: ¿Cómo podemos jugar con nuestra voz y nuestras palmas hoy en «${{t}}»?`,
      `Escuchando un ejemplo preguntamos: ¿Cuántos golpes de voz tiene esta palabra? ¿Se animan a descubrirlo en «${{t}}»?`
    ];
    const acts = [
      `1) Juego rítmico grupal: Observamos tarjetas ilustradas y pronunciamos sus nombres acompañando con palmadas y zapateos en «${{t}}». 2) Dinámica por equipos: Clasificamos imágenes en la pizarra según sus sonidos o cantidad de palmadas usando tapitas o círculos. 3) Registro gráfico: Dibujamos las figuras trabajadas y pintamos un círculo por cada palmada realizada.`,
      `1) Calentamiento vocal: Jugamos con ecos, ritmos y gestos divertidos preparándonos para «${{t}}». 2) Exploración con imágenes: Cada niño saca una tarjeta de la bolsa mágica y juega con el grupo a expresar su sonido o rima en «${{t}}». 3) Ficha creativa: Coloreamos y decoramos las palabras descubiertas hoy.`,
      `1) Ronda de palabras: En semicírculo giramos la ruleta y descubrimos las imágenes de «${{t}}». 2) Juego verbal activo: Saltamos dentro de aros o damos palmadas por cada sílaba/sonido de las palabras elegidas. 3) Socialización: Dibujamos nuestra palabra favorita y la compartimos en asamblea.`,
      `1) Escucha atenta: Descubrimos objetos reales del aula vinculados a «${{t}}». 2) Reto sonoro: En mesas jugamos con tarjetas léxicas, palmadas e instrumentos de percusión para resolver «${{t}}». 3) Expresión en hoja: Plasmamos mediante dibujos los elementos con los que jugamos.`
    ];
    const cies = [
      `En asamblea comentamos: ¿Con qué palabras jugamos hoy en «${{t}}»? ¿Fue fácil o difícil acompañarnos con palmadas?`,
      `Reflexionamos juntos: ¿Qué aprendimos hoy en «${{t}}»? ¿Cuál fue la palabra o juego que más les divirtió?`,
      `Mostrando nuestras fichas preguntamos: ¿Cómo descubrimos los sonidos en «${{t}}»? Felicitamos la participación de todos.`,
      `En círculo final dialogamos: ¿Qué hicimos primero y qué hicimos después en «${{t}}»? Nos despedimos con una rima alegre.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (compId === "mat_cantidad" || hasAny(["contamo", "contando", "cantidad", "coleccion", "numero", "seriamo", "agrupamo", "mayor", "menor", "mucho", "poco", "secuencia"])) {{
    const mots = [
      `La docente presenta una 'Canasta Sorpresa' con tapitas, frutas de juguete, bloques y tarjetas numéricas para jugar en «${{t}}».`,
      `El títere 'Numerín' llega con varios envases y objetos mezclados pidiendo ayuda a los niños para resolver «${{t}}».`,
      `Cantamos una canción de conteo con los dedos y descubrimos sobre la mesa materiales coloridos preparados para «${{t}}».`,
      `Presentamos una alfombra de números y una caja con pompones y pinzas para iniciar el reto matemático de «${{t}}».`
    ];
    const sabs = [
      `Preguntamos al grupo: ¿Qué materiales observamos? ¿Cómo podemos ordenarlos, agruparlos o contarlos en «${{t}}»?`,
      `Dialogamos en asamblea: ¿Dónde habrá muchos y dónde habrá pocos? ¿Cómo resolveremos juntos «${{t}}»?`,
      `Conversamos: ¿De qué manera podemos saber cuántos elementos hay en cada grupo durante «${{t}}»?`,
      `Observando los objetos preguntamos: ¿Qué criterio usaremos hoy para ordenar o contar en «${{t}}»?`
    ];
    const acts = [
      `1) Vivenciación corporal: Jugamos en el centro del salón agrupándonos y contando con nuestro propio cuerpo al ritmo de la pandereta. 2) Manipulación de material concreto: En mesas, cada equipo utiliza tapitas, bloques, semillas y envases para resolver «${{t}}» comparando y contando colecciones. 3) Representación gráfica: Dibujamos en nuestra hoja las agrupaciones o series formadas y explicamos cuántos elementos contamos.`,
      `1) Juego motor matemático: Saltamos en aros o caminos numéricos contando en voz alta junto con nuestros amigos. 2) Exploración en equipos: Usamos bandejas clasificadoras, botones grandes y tarjetas para experimentar paso a paso «${{t}}». 3) Verbalización y dibujo: Plasmamos con crayolas lo realizado y comentamos cómo lo ordenamos.`,
      `1) Dinámica en patio/aula: Nos ordenamos en filas y grupos según las consignas lúdicas de «${{t}}». 2) Trabajo con material concreto: Manipulamos cubos encajables, palitos y siluetas para agrupar, seriar o contar en «${{t}}». 3) Cierre gráfico: Pegamos siluetas y dibujamos el resultado de nuestro reto matemático.`,
      `1) Reto corporal: Jugamos a 'Simón dice' formando colecciones rápidas con nuestros compañeros. 2) Laboratorio matemático: Con pompones de colores, vasitos y fichas concretas desarrollamos «${{t}}» ayudándonos en equipo. 3) Exposición: Mostramos nuestro dibujo matemático y verbalizamos qué descubrimos.`
    ];
    const cies = [
      `En asamblea reflexionamos: ¿Cómo contamos u ordenamos los materiales hoy en «${{t}}»? ¿Qué fue lo que más nos gustó hacer?`,
      `Compartiendo nuestros dibujos preguntamos: ¿Qué aprendimos hoy con los materiales concretos en «${{t}}»? ¿Cómo lo logramos?`,
      `Dialogamos en círculo: ¿Qué estrategia usamos para resolver «${{t}}»? ¿Compartimos los materiales con nuestros amigos?`,
      `Con ayuda de tarjetas comentamos: ¿Para qué nos sirve aprender a contar y ordenar como hicimos en «${{t}}»? Nos aplaudimos con alegría.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (compId === "mat_forma") {{
    const mots = [
      `La docente muestra una 'Bolsa de Exploradores' con bloques geométricos, cintas y objetos del aula de distintas formas y tamaños para «${{t}}».`,
      `Desplegamos un 'Mapa del Tesoro del Salón' con flechas y figuras de colores que nos invitan a jugar en «${{t}}».`,
      `Presentamos un dado gigante con formas y posiciones espaciales para descubrir el reto del día en «${{t}}».`,
      `Con una caja táctil misteriosa, los niños tocan y adivinan qué formas u objetos usaremos hoy en «${{t}}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué formas o tamaños tienen estos objetos? ¿A qué cosas de nuestro salón se parecen en «${{t}}»?`,
      `Conversamos en semicírculo: ¿Dónde están ubicados estos elementos (cerca, lejos, arriba, abajo) para jugar a «${{t}}»?`,
      `Dialogamos: ¿Cómo podemos construir o desplazarnos usando las formas y caminos de «${{t}}»?`,
      `Observando el material preguntamos: ¿Cuáles son más largos, cortos, grandes o pequeños en «${{t}}»?`
    ];
    const acts = [
      `1) Vivencia espacial con el cuerpo: Recorremos caminos trazados con cinta en el piso y formamos figuras o posiciones con nuestro cuerpo. 2) Construcción con material concreto: En mesas manipulamos bloques geométricos, cajas, lanas y piezas de encaje para desarrollar «${{t}}». 3) Representación gráfica: Dibujamos o armamos un collage con las formas y ubicaciones exploradas hoy.`,
      `1) Circuito de orientación: Nos ubicamos dentro y fuera de aros, cerca y lejos de las mesas siguiendo consignas lúdicas de «${{t}}». 2) Exploración concreta: Comparan tamaños, formas y longitudes usando cintas, palitos bajalenguas y figuras para resolver «${{t}}». 3) Dibujo creativo: Trazan en su hoja lo construido y explican qué formas utilizaron.`,
      `1) Juego corporal en equipos: Caminamos sobre siluetas gigantes en el suelo reconociendo sus lados y curvas. 2) Taller con material concreto: Clasificamos y armamos construcciones creativas vinculadas a «${{t}}» asociándolas con objetos reales. 3) Socialización: Presentamos nuestras creaciones y dibujamos la figura que más nos gustó.`,
      `1) Dinámica del explorador: Seguimos pistas espaciales por el aula para encontrar las piezas de «${{t}}». 2) Manos a la obra: Usamos geoplanos, plastilina y bloques de madera para modelar las formas y posiciones de «${{t}}». 3) Registro en hoja: Pintamos y decoramos nuestra ficha espacial.`
    ];
    const cies = [
      `En asamblea comentamos: ¿Qué formas, tamaños o ubicaciones descubrimos hoy en «${{t}}»? ¿Cómo construimos nuestros trabajos?`,
      `Mostrando nuestros dibujos reflexionamos: ¿Qué aprendimos al explorar el espacio y los objetos en «${{t}}»? ¿Qué fue lo más divertido?`,
      `Dialogamos en ronda: ¿Qué materiales usamos para resolver «${{t}}»? ¿En qué objetos de casa o del aula vemos estas formas?`,
      `Celebramos nuestros logros preguntando: ¿Cómo trabajamos en equipo durante «${{t}}»? Nos despedimos con un fuerte aplauso.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (compId === "com_arte") {{
    const mots = [
      `La docente ambienta el aula con una melodía alegre y abre un cofre artístico con pinturas, pañuelos e instrumentos para «${{t}}».`,
      `Nos colocamos mandiles de pequeños artistas y descubrimos una mesa llena de colores, texturas y materiales para crear en «${{t}}».`,
      `Escuchamos ritmos festivos con cajón y pandereta detrás de una cortina decorada para dar inicio a «${{t}}».`,
      `Abrimos el 'Baúl de la Creatividad' con accesorios, cintas y elementos plásticos preparados para «${{t}}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué materiales o sonidos descubrimos hoy? ¿Qué nos gustaría crear o expresar en «${{t}}»?`,
      `Conversamos en asamblea: ¿Cómo nos sentimos al escuchar esta música o ver estos colores para «${{t}}»?`,
      `Dialogamos: ¿De qué manera podemos combinar estos materiales artísticos en «${{t}}» cuidando el aula?`,
      `Preguntamos al grupo: ¿Qué pasos, trazos o diseños imaginan que podemos hacer juntos en «${{t}}»?`
    ];
    const acts = [
      `1) Exploración sensorial: Manipulamos libremente los materiales o escuchamos los ritmos sintiendo texturas, sonidos y colores de «${{t}}». 2) Creación y expresión artística: Desarrollamos con libertad y alegría «${{t}}» mediante la pintura, el baile, el canto o el collage creativo. 3) Galería y socialización: Exhibimos nuestras obras o presentaciones en un círculo festivo y comentamos lo que expresamos.`,
      `1) Asamblea artística: Observamos los insumos preparados y acordamos compartirlos con armonía. 2) Manos al arte: Cada niño experimenta combinando colores, técnicas gráfico-plásticas o movimientos rítmicos para dar vida a «${{t}}». 3) Exposición en mural: Colocamos nuestras creaciones en el panel del salón y valoramos el talento de cada compañero.`,
      `1) Despertar expresivo: Calentamos nuestras manos y cuerpo al compás de una canción motivadora. 2) Taller vivencial: En equipos creamos, decoramos o bailamos desarrollando paso a paso «${{t}}» con entusiasmo. 3) Círculo de apreciación: Compartimos cómo elaboramos nuestro proyecto artístico y cómo nos sentimos.`,
      `1) Contacto con los materiales: Descubrimos las posibilidades expresivas de las pinturas, papeles o instrumentos para «${{t}}». 2) Producción creativa: Plasmamos nuestra imaginación en «${{t}}» acompañados de música suave. 3) Cierre festivo: Presentamos con orgullo nuestro trabajo terminado a toda la clase.`
    ];
    const cies = [
      `En asamblea artística comentamos: ¿Cómo nos sentimos al expresarnos hoy en «${{t}}»? ¿Qué materiales o ritmos nos gustaron más?`,
      `Observando nuestra galería reflexionamos: ¿Qué creamos hoy en «${{t}}»? ¿Cómo cuidamos y compartimos los materiales?`,
      `En ronda final dialogamos: ¿Qué fue lo más hermoso de participar juntos en «${{t}}»? Nos brindamos un aplauso cariñoso.`,
      `Compartimos con alegría: ¿Qué le contaremos a nuestra familia sobre lo que creamos hoy en «${{t}}»?`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (compId === "ps_convive" || compId === "ps_identidad") {{
    const mots = [
      `La docente presenta una breve dramatización con dos títeres amigos que aprenden a ayudarse y valorarse en «${{t}}».`,
      `Pasamos por el círculo la 'Caja del Espejo Mágico', donde cada niño descubre lo valioso y especial que es para «${{t}}».`,
      `Mostramos láminas grandes ilustradas sobre momentos de amistad, buen trato y colaboración vinculados a «${{t}}».`,
      `Entonamos una canción sobre la amistad y el respeto mientras descubrimos un mural en blanco para construir «${{t}}».`
    ];
    const sabs = [
      `Conversamos en asamblea: ¿Qué ocurrió con los títeres/imágenes? ¿Por qué es importante lo que veremos hoy en «${{t}}»?`,
      `Preguntamos al grupo: ¿Cómo nos sentimos cuando nos tratan con cariño y nos incluyen en «${{t}}»?`,
      `Dialogamos: ¿Qué cualidades nos hacen únicos y cómo podemos convivir en armonía durante «${{t}}»?`,
      `En semicírculo preguntamos: ¿Qué acuerdos o acciones de buen trato practicaremos hoy en «${{t}}»?`
    ];
    const acts = [
      `1) Diálogo y reflexión: Conversamos en asamblea sobre situaciones cotidianas del aula relacionadas con «${{t}}», identificando acciones de respeto y empatía. 2) Dinámica vivencial cooperativa: Participamos en un juego integrador por parejas y equipos donde nos ayudamos mutuamente y valoramos nuestras cualidades. 3) Compromiso y dibujo: Elaboramos un mural con nuestras huellas y dibujos asumiendo compromisos de buen trato.`,
      `1) Rueda de emociones y saberes: Cada niño expresa cómo se siente y qué piensa sobre «${{t}}» usando tarjetas o un muñeco portavoz. 2) Juego de convivencia: Realizamos desafíos cooperativos en el salón practicando la inclusión, los turnos y las palabras mágicas. 3) Creación simbólica: Decoramos corazones o siluetas con nuestro nombre para el panel de la amistad.`,
      `1) Observación de casos: Analizamos juntos láminas de convivencia sobre «${{t}}» proponiendo soluciones afectuosas. 2) Acción en equipo: Trabajamos unidos en una actividad práctica de colaboración y cuidado de nuestro espacio escolar. 3) Expresión gráfica: Dibujamos cómo practicamos el respeto con nuestros amigos hoy.`,
      `1) Asamblea del corazón: Reconocemos nuestras cualidades y las de nuestros compañeros en torno a «${{t}}». 2) Vivencia grupal: Compartimos una dinámica festiva de integración donde todos tienen un rol importante. 3) Cartel del aula: Estampamos nuestras manitos alrededor de los acuerdos aprendidos.`
    ];
    const cies = [
      `En círculo reflexionamos: ¿Qué aprendimos hoy sobre el buen trato y la convivencia en «${{t}}»? ¿Cómo nos sentimos al trabajar unidos?`,
      `Observando nuestro mural comentamos: ¿Qué compromiso asumimos hoy en «${{t}}»? ¿Por qué todos somos importantes en el salón?`,
      `Dialogamos con afecto: ¿Qué fue lo que más nos gustó compartir con nuestros compañeros en «${{t}}»? Nos damos un abrazo grupal.`,
      `En asamblea final respondemos: ¿Cómo practicaremos en el aula y en casa lo aprendido hoy en «${{t}}»?`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (compId === "psico_motricidad") {{
    const mots = [
      `En la sala o patio, realizamos un calentamiento divertido con música rítmica y descubrimos los aros, conos y colchonetas para «${{t}}».`,
      `La docente agita una pandereta mágica: caminamos lento como tortugas y saltamos como conejitos preparándonos para «${{t}}».`,
      `Desplegamos cintas y telas multicolores en el patio invitando a los niños a mover todo el cuerpo en «${{t}}».`,
      `Iniciamos con un cuento motor corto imitando movimientos de animales aventureros rumbo a «${{t}}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué movimientos podemos hacer con nuestro cuerpo en este circuito de «${{t}}»? ¿Cómo nos cuidaremos al jugar?`,
      `Dialogamos en ronda: ¿Qué partes de nuestro cuerpo moveremos hoy en «${{t}}»? Recordamos nuestros acuerdos de seguridad.`,
      `Conversamos: ¿Cómo podemos mantener el equilibrio y coordinar nuestros pasos usando los materiales de «${{t}}»?`,
      `Observando las estaciones preguntamos: ¿De qué formas creativas podemos pasar por cada reto de «${{t}}»?`
    ];
    const acts = [
      `1) Expresividad motriz: Recorremos libremente y en circuito las estaciones de equilibrio, saltos en aros, reptado y lanzamientos desarrollando «${{t}}». 2) Relajación y vuelta a la calma: Recostados en colchonetas respiramos suave como un globo que se infla y desinfla escuchando música instrumental. 3) Representación gráfico-plástica: En hojas dibujamos o modelamos con plastilina el movimiento que más disfrutamos.`,
      `1) Juego motor activo: Experimentamos desplazamientos a distintas velocidades, giros y coordinación corporal con pelotas y cintas en «${{t}}». 2) Respiración consciente: Sentados en círculo sentimos los latidos de nuestro corazón y relajamos brazos y piernas. 3) Dibujo vivencial: Plasmamos con crayolas cómo se movió nuestro cuerpo hoy.`,
      `1) Circuito de aventuras: Superamos con autonomía túneles, líneas de piso y obstáculos suaves preparados para «${{t}}». 2) Momento de calma: Realizamos estiramientos suaves acompañados del sonido de una plumita o campana. 3) Socialización gráfica: Dibujamos la estación favorita del circuito y la mostramos al grupo.`,
      `1) Dinámica corporal cooperativa: Jugamos con telas, aros y caminos motores ayudándonos entre amigos en «${{t}}». 2) Relajación sensorial: Cerramos los ojos unos instantes escuchando sonidos suaves de la naturaleza. 3) Expresión en papel: Representamos mediante el dibujo nuestra aventura motriz.`
    ];
    const cies = [
      `En asamblea comentamos: ¿Qué movimientos realizamos hoy en «${{t}}»? ¿Cómo se sintió nuestro cuerpo al jugar y al relajarnos?`,
      `Mostrando nuestros dibujos preguntamos: ¿Qué estación del juego motriz «${{t}}» les gustó más y cómo cuidamos a nuestros amigos?`,
      `Reflexionamos juntos: ¿Qué partes de nuestro cuerpo usamos hoy en «${{t}}»? Felicitamos la energía y el respeto de todos.`,
      `En círculo final dialogamos: ¿Qué reto motriz logramos superar hoy en «${{t}}»? Nos despedimos con un aplauso alegre.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  if (compId === "cyt_indaga") {{
    const mots = [
      `La docente se pone lentes de 'Científica Curiosa' y presenta una bandeja con lupas, envases y elementos reales para investigar «${{t}}».`,
      `Llega al salón el 'Maletín del Explorador' con muestras naturales y una pregunta misteriosa sobre «${{t}}».`,
      `Mostramos una caja sensorial donde los niños tocan y huelen pistas antes de descubrir el experimento de «${{t}}».`,
      `Un títere investigador presenta recipientes transparentes e insumos seguros invitando a descubrir qué ocurrirá en «${{t}}».`
    ];
    const sabs = [
      `Preguntamos en asamblea: ¿Qué observamos en la mesa? ¿Qué creen que pasará si experimentamos hoy en «${{t}}»?`,
      `Dialogamos: ¿Qué sabemos acerca de estos elementos de «${{t}}»? Anotamos las hipótesis de los niños en un papelote.`,
      `Conversamos con curiosidad: ¿Por qué ocurrirá este fenómeno en «${{t}}»? ¿Cómo podemos comprobarlo?`,
      `Preguntamos al grupo: ¿Qué materiales e instrumentos usaremos para investigar «${{t}}» como pequeños científicos?`
    ];
    const acts = [
      `1) Formulación de hipótesis: Planteamos la pregunta investigable sobre «${{t}}» y registramos las predicciones de los niños en la pizarra. 2) Experimentación y observación: En equipos exploran los materiales con lupas y recipientes, observando atentamente los cambios, texturas o reacciones. 3) Registro y conclusiones: Comparamos lo ocurrido con nuestras ideas iniciales y dibujamos el antes y después en nuestra ficha científica.`,
      `1) Problematización: Observamos de cerca las muestras de «${{t}}» y proponemos cómo investigarlas. 2) Acción experimental: Manipulamos paso a paso los insumos en nuestras mesas registrando colores, formas o transformaciones. 3) Comunicación de hallazgos: Exponemos nuestros dibujos explicando qué descubrimos hoy.`,
      `1) Pregunta curiosa: Dialogamos sobre nuestras dudas e ideas previas en torno a «${{t}}». 2) Exploración sensorial y científica: Usamos instrumentos sencillos para experimentar y comprobar nuestras hipótesis en equipo. 3) Conclusión gráfica: Elaboramos un mural con los resultados de nuestra indagación.`,
      `1) Predicciones en equipo: Anticipamos qué sucederá con los materiales de «${{t}}». 2) Manos a la ciencia: Realizamos la experiencia práctica guiada por la docente observando cada detalle con asombro. 3) Socialización: Dibujamos nuestro descubrimiento y recibimos una estrellita de investigadores.`
    ];
    const cies = [
      `En asamblea científica reflexionamos: ¿Qué descubrimos hoy al investigar «${{t}}»? ¿Se cumplieron nuestras hipótesis iniciales?`,
      `Mostrando nuestras fichas comentamos: ¿Qué pasos seguimos en el experimento de «${{t}}»? ¿Qué fue lo que más nos sorprendió?`,
      `Dialogamos en círculo: ¿Cómo usamos las lupas y materiales hoy en «${{t}}»? ¿Qué le contaremos en casa sobre este descubrimiento?`,
      `Concluimos preguntando: ¿Por qué fue importante observar y experimentar en «${{t}}»? Nos aplaudimos como grandes investigadores.`
    ];
    return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
  }}

  const mots = [
    `La docente presenta una 'Caja Sorpresa' con láminas grandes y objetos reales relacionados con «${{t}}», invitando a descubrirlos con una adivinanza.`,
    `Presentamos el 'Micrófono Mágico' y una ruleta de imágenes sobre «${{t}}» para motivar la participación de todos en asamblea.`,
    `Un peluche viajero llega al salón con fotografías y tarjetas curiosas para abrir la conversación acerca de «${{t}}».`,
    `Mostramos un mural ilustrado cubierto con pistas de colores que los niños van destapando para descubrir el tema «${{t}}».`
  ];
  const sabs = [
    `En semicírculo preguntamos: ¿Qué observamos en las imágenes? ¿Qué sabemos o hemos vivido acerca de «${{t}}»?`,
    `Dialogamos con el grupo: ¿Por qué será importante conversar hoy sobre «${{t}}»? ¿Qué ideas quieren compartir?`,
    `Con la pelota preguntona conversamos: ¿Qué experiencias tenemos sobre «${{t}}»? Anotamos sus aportes en un papelote.`,
    `Preguntamos con entusiasmo: ¿Qué nos gustaría aprender y dialogar hoy en «${{t}}»?`
  ];
  const acts = [
    `1) Antes del diálogo: Nos organizamos en semicírculo, recordamos escuchar con atención al compañero y observamos las láminas de «${{t}}». 2) Durante el diálogo: Cada niño expresa espontáneamente sus ideas, vivencias y propuestas sobre «${{t}}», mientras la docente las registra con dibujos sencillos en un organizador visual. 3) Después del diálogo: Dibujamos en una hoja lo que más nos gustó conversar hoy y lo exponemos al grupo.`,
    `1) Apertura en asamblea: Exploramos los materiales y tarjetas disparadoras de «${{t}}». 2) Intercambio oral: Usando el micrófono mágico, comentamos por turnos nuestras opiniones, preguntas y experiencias sobre «${{t}}» en un clima de confianza. 3) Representación gráfica: Plasmamos con crayolas nuestra idea principal para el mural del salón.`,
    `1) Observación guiada: Describimos las escenas presentadas sobre «${{t}}» en la pizarra. 2) Dinámica comunicativa: Participamos en juegos de expresión oral y diálogo grupal construyendo juntos un mapa de ideas sobre «${{t}}». 3) Socialización: Presentamos brevemente nuestro dibujo a los amigos de nuestra mesa.`,
    `1) Preparación: Acordamos levantar la mano y esperar nuestro turno para hablar sobre «${{t}}». 2) Rueda de conversación: Compartimos saberes y anécdotas vinculadas a «${{t}}» apoyándonos en gestos y vocabulario cotidiano. 3) Cierre gráfico: Decoramos nuestra ficha temática y leemos juntos las ideas del papelote.`
  ];
  const cies = [
    `En asamblea reflexionamos: ¿Sobre qué conversamos hoy en «${{t}}»? ¿Cómo nos sentimos al expresar nuestras ideas y escuchar a los amigos?`,
    `Observando nuestro papelote preguntamos: ¿Qué aprendimos hoy con los aportes de todos en «${{t}}»? ¿Qué fue lo que más nos gustó?`,
    `En ronda final comentamos: ¿Por qué fue importante dialogar sobre «${{t}}»? La docente felicita con afecto la participación del grupo.`,
    `Con el dado de la reflexión respondemos: ¿Qué hicimos hoy en «${{t}}» y qué le contaremos a nuestra familia al llegar a casa?`
  ];
  return {{ mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] }};
}}

export function contextualTallerForTitle(tallerTitulo, edad = "4 años", variant = 0) {{
  const t = String(tallerTitulo || "").trim();
  if (!t) return {{ inicio: "", desarrollo: "", cierre: "", bloque: "" }};
  const tl = normText(t);
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;
  const hasAny = (arr) => arr.some((k) => tl.includes(normText(k)));

  let inicios, desarrollos, cierres;

  if (hasAny(["figura", "geometric", "forma", "circulo", "cuadrado", "triangulo"])) {{
    inicios = [
      `INICIO: La docente canta una canción corta que represente al Círculo (que rueda como el sol) y al Cuadrado (que tiene cuatro lados).\\nLa docente saca de una bolsa mágica, figuras grandes de círculo y cuadrado.\\nCuento/Canción, Figuras grandes de círculo y cuadrado. Pregunta ¿Conocen estas figuras? ¿Cómo se llama esta (círculo)? ¿Y esta (cuadrado)? ¿Qué cosas en nuestra aula se parecen a un círculo? ¿Y a un cuadrado?\\nHoy vamos a jugar con estas formas. Vamos a tocarlas, a nombrarlas y a buscar todo lo que se les parezca. ¡Seremos detectives de formas!`,
      `INICIO: La docente entona una rima musical sobre las formas geométricas mientras muestra un cofre colorido para el taller «${{t}}».\\nSaca del cofre siluetas grandes de círculo, cuadrado y triángulo de colores vivos.\\nPregunta al grupo: ¿Cómo se llaman estas figuras? ¿Cuántas esquinas o lados tienen? ¿Qué juguetes del salón tienen estas formas?\\nHoy participaremos en el taller «${{t}}»: exploraremos las figuras, las clasificaremos y construiremos creaciones divertidas.`,
      `INICIO: Con ayuda de un títere explorador y una pandereta, cantamos la canción de las formas para iniciar «${{t}}».\\nLa docente presenta en la alfombra figuras gigantes de microporoso.\\nDialogamos: ¿Qué diferencias observan entre la figura que rueda y la que tiene lados rectos? ¿Dónde las hemos visto antes?\\n¡Hoy jugaremos a clasificar, agrupar y armar figuras creativas con todo nuestro equipo!`,
      `INICIO: La docente presenta una 'Caja Sensorial de las Formas' e invita a descubrir qué objetos guarda para «${{t}}».\\nAl sacar las figuras grandes, cantamos una melodía corta describiendo sus bordes y colores.\\nPregunta: ¿Qué figura es esta? ¿Qué objetos de nuestra aula o lonchera tienen la misma forma?\\nHoy vamos a divertirnos en «${{t}}» tocando, agrupando y creando figuras en equipo.`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan sets de figuras pequeñas (círculos, cuadrados y algún triángulo) a cada niño o grupo pequeño. ¡Jueguen libremente con las formas! Tóquenlas, volteen, pónganlas una encima de la otra, construyan.\\nLa docente observa y fomenta la verbalización: ¿Qué estás tocando? ¿Esa es redonda o tiene puntas?\\nLa docente dirige la actividad hacia la clasificación, usando las siluetas grandes en el piso:\\na) Identificación de la Figura: ¡Solo vamos a buscar los CÍRCULOS! ¡Rápidos, círculos, círculos! Pongan todos sus círculos en la silueta grande del círculo. (Se refuerza el nombre y la forma).\\nb) Identificación del Cuadrado: Se repite la acción con el CUADRADO.\\nc) Asociación al Entorno: Ahora, busquen un objeto en el aula que sea un cuadrado (ej. un libro, una caja) y pónganlo en el clasificador de cuadrados.\\nSe revisa lo que se logró: ¡Miren qué bien lo hicieron! ¡Aquí tenemos todos los círculos y aquí todos los cuadrados!\\nCon las figuras grandes, la docente y los niños construyen un robot o una casa en la pizarra, nombrando cada figura que utilizan.`,
      `DESARROLLO: Se reparten bandejas con piezas geométricas de distintos tamaños y colores a cada mesa para desarrollar «${{t}}». Los niños manipulan y exploran libremente sus bordes.\\nLa docente acompaña preguntando: ¿Cuántos lados tiene la pieza que elegiste? ¿Qué podemos armar si las juntamos?\\nLuego organizamos el juego guiado en el centro del salón:\\na) Reconocimiento y Agrupación: A la señal de la pandereta, agrupamos todas las figuras redondas dentro del aro amarillo nombrando su forma.\\nb) Clasificación por Lados: Ubicamos los cuadrados y triángulos en sus siluetas correspondientes comparando sus esquinas.\\nc) Búsqueda de Detectives: Cada niño relaciona su figura con un objeto real del aula (reloj, ventana, bloque, mesa) y lo muestra al grupo.\\nRevisamos juntos nuestras colecciones celebrando los aciertos de cada equipo.\\nFinalmente, armamos en un papelote un tren o cohete colectivo combinando las figuras geométricas trabajadas.`,
      `DESARROLLO: Cada niño recibe bloques lógicos, cintas y figuras de cartulina para explorar libremente en «${{t}}».\\nLa docente motiva el diálogo: ¿Cómo se siente el borde de esta figura? ¿Cuál es más grande o pequeña?\\nPasamos a la dinámica grupal con caminos y siluetas en el piso:\\na) Exploración de la primera forma: Caminamos sobre el contorno del CÍRCULO gigante y colocamos dentro todas las fichas circulares.\\nb) Exploración de la segunda forma: Recorremos las líneas rectas del CUADRADO y agrupamos las piezas de cuatro lados iguales.\\nc) Relación con objetos cotidianos: Identificamos en el salón objetos que tengan estas formas y los asociamos con nuestras tarjetas.\\nVerificamos en asamblea cómo quedaron clasificadas todas las figuras.\\nEn parejas construyen un paisaje, casita o personaje pegando figuras geométricas en su hoja.`,
      `DESARROLLO: Entregamos piezas de tangram infantil y siluetas geométricas para que los niños jueguen y armen libremente en «${{t}}».\\nLa docente observa y pregunta: ¿Qué figuras estás combinando? ¿Cuál tiene líneas curvas y cuál tiene puntas?\\nRealizamos la actividad estructurada por estaciones:\\na) Estación de Círculos: Seleccionan y encajan todos los círculos según su tamaño verbalizando su nombre.\\nb) Estación de Cuadrados y Triángulos: Clasifican las figuras de lados rectos colocándolas en el tablero del aula.\\nc) Conexión con el Aula: Nombran objetos del entorno escolar que coinciden con cada silueta del clasificador.\\nObservamos el tablero completo y aplaudimos el trabajo de los equipos.\\nEntre todos armamos una figura creativa gigante en la pizarra mencionando cada forma utilizada.`
    ];
    cierres = [
      `CIERRE: ¿Qué figura te gustó más, el círculo o el cuadrado? ¿Qué construiste con las figuras? ¿Fue fácil o difícil encontrar las formas en el aula?`,
      `CIERRE: ¿Qué figuras descubrimos hoy en el taller «${{t}}»? ¿Qué personaje o construcción armamos juntos en la pizarra? ¿Cómo nos sentimos al jugar?`,
      `CIERRE: ¿Cuál fue tu forma favorita durante «${{t}}»? ¿Qué objetos del salón se parecían a nuestras figuras? Ordenamos los materiales cantando.`,
      `CIERRE: ¿Cómo agrupamos las figuras hoy en «${{t}}»? ¿Qué fue lo más divertido de ser detectives de formas? Nos felicitamos con un fuerte aplauso.`
    ];
  }} else if (hasAny(["chef", "receta", "cocina", "brocheta", "fruta", "ensalada", "preparamos", "alimento", "nutritiv"])) {{
    inicios = [
      `INICIO: La docente recibe a los niños con gorrito de cocinero y canta una canción corta sobre los alimentos ricos y saludables para iniciar el taller «${{t}}».\\nLa docente saca de una canasta cubierta con un mantel mágico los ingredientes, utensilios seguros y un recetario ilustrado.\\nPregunta: ¿Conocen estos ingredientes? ¿Qué colores, aromas y formas tienen? ¿Qué creen que prepararemos hoy como pequeños chefs?\\nHoy vamos a participar en «${{t}}»: nos lavaremos las manos, seguiremos los pasos de la receta y prepararemos algo delicioso.`,
      `INICIO: Con una canción alegre del 'Mini Chef', la docente presenta en asamblea una bandeja sorpresa con los insumos para «${{t}}».\\nMostramos en la pizarra el cartel con pictogramas de la receta del día.\\nDialogamos: ¿Qué ingredientes observamos? ¿Por qué es importante lavarnos bien las manos antes de preparar alimentos?\\n¡Hoy seremos grandes cocineros en «${{t}}», combinando sabores, colores y contando cada ingrediente!`,
      `INICIO: Un títere cocinero visita el aula con su cucharón y una caja de ingredientes frescos para el taller «${{t}}».\\nLos niños observan y huelen los insumos mientras leemos las imágenes del recetario.\\nPregunta: ¿Qué ingrediente va primero? ¿Qué utensilios utilizaremos con cuidado?\\nHoy prepararemos paso a paso «${{t}}» trabajando con higiene, orden y alegría.`,
      `INICIO: Nos colocamos nuestros mandiles y gorros de chef cantando una rima corta para comenzar «${{t}}».\\nLa docente descubre los recipientes con ingredientes sobre la mesa principal.\\nPregunta: ¿De qué color y textura es cada ingrediente? ¿Han preparado algo parecido en casa?\\n¡Manos limpias y listas para crear y degustar en nuestro taller «${{t}}»!`
    ];
    desarrollos = [
      `DESARROLLO: Con las manos limpias, se entregan platos, utensilios seguros e ingredientes por mesa para desarrollar «${{t}}». Los niños observan sus colores, olores y texturas.\\nLa docente acompaña y fomenta la verbalización: ¿Qué ingrediente estás tomando? ¿Es suave, dulce, grande o pequeño?\\nLa docente guía la preparación paso a paso siguiendo el cartel de la receta:\\na) Reconocimiento y Selección: Identificamos y seleccionamos los ingredientes limpios colocándolos en orden sobre nuestra bandeja.\\nb) Preparación y Combinación: Pelamos, trozamos o ensartamos con cuidado cada porción siguiendo la secuencia y contando las cantidades.\\nc) Presentación Creativa: Decoramos nuestro plato de forma divertida y dejamos limpia y ordenada nuestra mesa de trabajo.\\nSe revisa lo que logramos: ¡Miren qué coloridos y apetitosos quedaron nuestros platos de hoy!\\nEn asamblea agradecemos los alimentos y degustamos juntos nuestra preparación compartiendo con alegría.`,
      `DESARROLLO: Cada equipo recibe sus recipientes e insumos para elaborar «${{t}}» respetando los acuerdos de higiene y cuidado.\\nLa docente conversa con las mesas: ¿Cuántos trozos pusiste? ¿Qué sabor y color tiene este alimento?\\nSeguimos la secuencia práctica del taller:\\na) Paso 1 - Alistamos los insumos: Nombramos cada ingrediente del recetario y verificamos que todos tengan sus utensilios.\\nb) Paso 2 - Manos a la receta: Combinamos, mezclamos o armamos nuestra preparación de «${{t}}» con autonomía.\\nc) Paso 3 - Decoración y degustación: Presentamos nuestra creación culinaria, limpiamos nuestro espacio y compartimos la degustación.\\nCelebramos lo bien que siguieron cada indicación de la receta.\\nLos niños comentan con entusiasmo los sabores y texturas que descubrieron al probar su preparación.`,
      `DESARROLLO: Se distribuyen los ingredientes y utensilios infantiles en cada mesa para iniciar la experiencia de «${{t}}».\\nLa docente motiva a describir lo que hacen: ¿Qué estás mezclando primero? ¿Cómo huele nuestra preparación?\\nDesarrollamos la actividad en tres momentos guiados:\\na) Exploración sensorial: Observan colores, formas y aromas de los ingredientes naturales.\\nb) Elaboración paso a paso: Siguen los pictogramas de la receta para armar «${{t}}» con coordinación y cuidado.\\nc) Compartir saludable: Muestran su plato terminado a sus compañeros y disfrutan juntos de lo preparado.\\nFelicitamos el orden, la limpieza y la colaboración de todos los pequeños chefs.\\nDibujan o comentan en la pizarra los ingredientes que utilizaron hoy.`,
      `DESARROLLO: Con nuestros gorros puestos, recibimos los materiales e insumos del taller «${{t}}».\\nLa docente pregunta mientras acompaña: ¿Qué paso sigue ahora según nuestra receta ilustrada?\\nAvanzamos ordenadamente en la preparación:\\na) Identificación de ingredientes: Nombramos y agrupamos los insumos que necesitamos en nuestro plato.\\nb) Acción de mini chefs: Preparamos con cuidado y creatividad «${{t}}», ayudándonos entre compañeros de mesa.\\nc) Orden y degustación: Guardamos los utensilios, limpiamos las mesas y saboreamos con alegría lo preparado.\\nObservamos el resultado final destacando la participación autónoma de cada niño y niña.\\nBrindamos un aplauso grupal a todos los cocineros del salón.`
    ];
    cierres = [
      `CIERRE: ¿Qué ingrediente te gustó más en «${{t}}»? ¿Qué pasos seguimos para prepararlo? ¿Fue fácil o difícil ser mini chefs hoy?`,
      `CIERRE: ¿Cómo nos sentimos preparando «${{t}}»? ¿Qué sabores y colores descubrimos? ¿Con quién prepararemos esta receta en casa?`,
      `CIERRE: ¿Qué hicimos primero y qué hicimos al final en «${{t}}»? ¿Por qué fue importante lavarnos las manos? Ordenamos el aula con alegría.`,
      `CIERRE: ¿Qué fue lo que más disfrutaste del taller «${{t}}»? ¿Te gustó compartir con tus amigos? Nos despedimos con un fuerte aplauso.`
    ];
  }} else if (hasAny(["vocal", "letra", "nombre", "trazo", "rima", "cuento", "lectura", "palabra"])) {{
    inicios = [
      `INICIO: La docente canta una canción rítmica corta y presenta una 'Maleta Mágica' con siluetas grandes e imágenes para el taller «${{t}}».\\nSaca de la maleta tarjetas ilustradas y letras/siluetas en relieve.\\nPregunta: ¿Conocen este sonido o imagen? ¿Cómo empieza esta palabra? ¿Qué objetos o nombres de amigos del aula se relacionan con «${{t}}»?\\nHoy vamos a jugar con los sonidos, trazos e imágenes: ¡los tocaremos, los nombraremos y crearemos con alegría!`,
      `INICIO: Con ayuda de un títere lector y una pandereta, entonamos una rima divertida alusiva a «${{t}}».\\nLa docente muestra en la pizarra figuras grandes y carteles coloridos del taller.\\nDialogamos: ¿Qué observamos en las láminas? ¿Cómo suena cuando lo pronunciamos todos juntos?\\n¡Hoy seremos exploradores de palabras y trazos en nuestro taller «${{t}}»!`,
      `INICIO: La docente abre un sobre gigante decorado con estrellas que trae las pistas visuales de «${{t}}».\\nCantamos una melodía corta acompañando con palmadas rítmicas.\\nPregunta al grupo: ¿Qué imágenes empiezan igual? ¿Cómo podemos trazar su forma en el aire con nuestro dedito?\\nHoy jugaremos en equipo a descubrir, clasificar y decorar en «${{t}}».`,
      `INICIO: Nos reunimos en semicírculo frente al cartel interactivo del taller «${{t}}».\\nLa docente saca de una caja sorpresa objetos reales y tarjetas grandes.\\nPregunta: ¿Cómo se llama cada objeto? ¿Qué tienen en común? ¿Quién se anima a señalarlo?\\n¡Vamos a divertirnos explorando y creando juntos en «${{t}}»!`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan tarjetas ilustradas, letras móviles y bandejas sensoriales a cada mesa para explorar libremente en «${{t}}».\\nLa docente observa y fomenta la verbalización: ¿Qué imagen tienes ahí? ¿Cómo suena al inicio y qué forma tiene su trazo?\\nLa docente guía la actividad lúdica en tres pasos:\\na) Vivenciación y Sonido: Pronunciamos juntos las palabras clave de «${{t}}» y trazamos su forma gigante en el aire y en el piso.\\nb) Clasificación con Imágenes: Buscamos entre las tarjetas todas las figuras que corresponden al tema y las ubicamos en la silueta grande de la pizarra.\\nc) Asociación y Creación: Relacionamos lo aprendido con nombres u objetos del aula y decoramos nuestra ficha con bolitas de papel crepé, plastilina o crayolas.\\nSe revisa lo que se logró: ¡Miren cuántas palabras e imágenes descubrimos y qué lindos quedaron nuestros trabajos!\\nCon las tarjetas grandes armamos juntos un mural colectivo en la pizarra nombrando cada elemento.`,
      `DESARROLLO: Cada niño recibe material concreto (plastilina, lanas, tarjetas y plantillas) para experimentar en «${{t}}».\\nLa docente acompaña preguntando: ¿Cómo estás formando tu trazo o figura? ¿Qué palabras recuerdas?\\nDesarrollamos la secuencia guiada del taller:\\na) Reconocimiento táctil: Recorremos con el dedo índice las siluetas en relieve y bandejas con sémola.\\nb) Juego de agrupación: Agrupamos en el panel del salón las imágenes que pertenecen a «${{t}}».\\nc) Producción gráfica: Modelamos con plastilina o decoramos con témperas y colores nuestra creación del día.\\nObservamos el panel terminado y aplaudimos los logros de cada grupo.\\nSocializamos en asamblea las palabras e imágenes aprendidas.`,
      `DESARROLLO: Repartimos juegos de tarjetas, sellos y hojas creativas en cada grupo pequeño para trabajar «${{t}}».\\nLa docente motiva el diálogo: ¿Qué figura encontraste? ¿A qué palabra del salón se parece?\\nOrganizamos la dinámica paso a paso:\\na) Identificación sonora y visual: Reconocemos el sonido y la forma principal jugando con palmadas.\\nb) Búsqueda rápida: Cada equipo selecciona las imágenes correctas y las pega dentro del cartel clasificador.\\nc) Decoración artística: Pintamos y trazamos en nuestra hoja aplicando técnicas gráfico-plásticas.\\nRevisamos en plenaria todas las tarjetas clasificadas.\\nColocamos nuestras hojas decoradas en el mural exhibidor del aula.`,
      `DESARROLLO: Se entregan materiales lúdicos y tarjetas léxicas por mesa para explorar «${{t}}».\\nLa docente fomenta la participación: ¿Qué descubriste en tu tarjeta? ¿Cómo lo representamos?\\nRealizamos las tres acciones del taller:\\na) Juego en el piso: Caminamos sobre el trazo o silueta gigante dibujada con cinta en el salón.\\nb) Asociación de tarjetas: Emparejamos cada símbolo o palabra con su ilustración correspondiente.\\nc) Expresión personal: Decoramos libremente nuestra plantilla con crayolas, stickers y papel lustre.\\nVerificamos juntos lo aprendido celebrando con entusiasmo.\\nLeemos en coro el cartel completo que armamos en la pizarra.`
    ];
    cierres = [
      `CIERRE: ¿Qué fue lo que más te gustó del taller «${{t}}»? ¿Qué palabras o figuras descubrimos hoy? ¿Fue fácil o difícil encontrarlas en el aula?`,
      `CIERRE: ¿Cómo decoraste tu trabajo en «${{t}}»? ¿Qué sonidos o trazos practicamos juntos? Guardamos los materiales en orden.`,
      `CIERRE: ¿Qué imagen te gustó más durante «${{t}}»? ¿Qué le contarás en casa sobre lo que hiciste hoy? Nos damos un aplauso.`,
      `CIERRE: ¿Cómo trabajamos en equipo durante «${{t}}»? ¿Qué aprendimos con las tarjetas y juegos? Felicitamos a todos con cariño.`
    ];
  }} else if (hasAny(["danza", "baile", "musica", "ritmo", "psicomot", "motor", "cuerpo", "movimiento", "circuito", "juego"])) {{
    inicios = [
      `INICIO: La docente invita a los niños a formar una ronda y canta una canción dinámica de calentamiento para iniciar el taller «${{t}}».\\nSaca de un baúl colorido pañuelos, cintas, aros o instrumentos de percusión.\\nPregunta: ¿Conocen estos materiales? ¿Qué movimientos o sonidos podemos hacer con ellos? ¿Cómo cuidaremos nuestro cuerpo y el de nuestros amigos al movernos?\\nHoy vamos a disfrutar del taller «${{t}}»: nos moveremos al ritmo de la música, jugaremos en equipo y expresaremos toda nuestra alegría.`,
      `INICIO: Escuchamos una melodía alegre y descubrimos en el centro del espacio los materiales preparados para «${{t}}».\\nLa docente muestra cómo suenan o se mueven las cintas, aros y panderetas.\\nPregunta al grupo: ¿Cómo podemos desplazarnos cuando la música suena rápido o lento? ¿Qué acuerdos de cuidado respetaremos?\\n¡Hoy participaremos con entusiasmo y energía en «${{t}}»!`,
      `INICIO: Con una canción de expresión corporal despertamos brazos, piernas y cabeza para comenzar «${{t}}».\\nLa docente presenta una bolsa mágica con implementos rítmicos y motores.\\nDialogamos: ¿Qué juegos o pasos podemos crear hoy con estos materiales?\\n¡Vamos a movernos, bailar y jugar todos juntos en «${{t}}»!`,
      `INICIO: Nos reunimos en asamblea en el patio o sala despejada para dar inicio a «${{t}}».\\nLa docente toca la pandereta con distintos ritmos y muestra los elementos del taller.\\nPregunta: ¿Qué partes del cuerpo moveremos hoy? ¿Están listos para seguir el ritmo?\\nHoy viviremos una aventura llena de movimiento y coordinación en «${{t}}».`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan los materiales del taller (pañuelos, aros, cintas o instrumentos) a cada niño para que exploren libremente sus movimientos en «${{t}}».\\nLa docente observa y anima al grupo: ¿Hacia dónde puedes mover tu material? ¿Puedes hacerlo arriba, abajo, rápido o lento?\\nLuego la docente guía la dinámica corporal y rítmica paso a paso:\\na) Exploración del Ritmo y Espacio: Nos desplazamos libremente por todo el salón siguiendo el pulso de la música sin chocarnos.\\nb) Secuencia o Juego Guiado: Realizamos los pasos, saltos o giros coordinados de «${{t}}» en parejas y en ronda.\\nc) Vuelta a la Calma y Representación: Nos recostamos o sentamos en círculo respirando suavemente como globos y dibujamos en una hoja lo que más disfrutamos.\\nSe celebra lo logrado: ¡Miren qué bien coordinaron sus movimientos y qué bonito compartieron el espacio!\\nEn círculo realizamos una última demostración alegre aplaudiendo a cada grupo.`,
      `DESARROLLO: Los niños manipulan y prueban libremente los implementos preparados para «${{t}}» en un espacio amplio y seguro.\\nLa docente fomenta la expresión: ¿Qué movimiento nuevo inventaste? ¿Cómo acompañamos el ritmo con nuestras palmas?\\nDesarrollamos la actividad central en tres momentos:\\na) Activación corporal: Movemos todo el cuerpo al compás de las claves o pistas musicales.\\nb) Reto colectivo: Participamos en las estaciones o coreografía lúdica de «${{t}}» colaborando con nuestros compañeros.\\nc) Relajación y dibujo: Escuchamos una melodía suave para descansar y plasmamos con crayolas nuestra experiencia.\\nDestacamos la alegría, coordinación y respeto mostrados por todos.\\nCompartimos nuestros dibujos en el mural del salón.`,
      `DESARROLLO: Repartimos los elementos expresivos del taller «${{t}}» invitando a los niños a crear movimientos espontáneos.\\nLa docente acompaña con entusiasmo: ¿Cómo nos movemos si la música sube o baja?\\nRealizamos la secuencia motriz y expresiva:\\na) Juego individual: Cada niño explora alturas, velocidades y equilibrios con su material.\\nb) Dinámica grupal: Formamos rondas, trenes o figuras colectivas desarrollando «${{t}}».\\nc) Calma y verbalización: Respiramos profundo, relajamos el cuerpo y comentamos cómo nos sentimos.\\nFelicitamos el entusiasmo y cuidado mutuo durante toda la sesión.\\nNos despedimos de la pista con un saludo artístico grupal.`,
      `DESARROLLO: Iniciamos la exploración activa con los materiales preparados para «${{t}}».\\nLa docente pregunta y guía: ¿De qué otra forma podemos pasar o bailar con nuestros amigos?\\nAvanzamos por las fases del taller:\\na) Desplazamiento libre: Reconocemos el espacio total y parcial moviéndonos con seguridad.\\nb) Acción principal: Ejecutamos con alegría los juegos o ritmos de «${{t}}».\\nc) Relajación y registro gráfico: Descansamos sobre petates y dibujamos el momento más divertido.\\nRevisamos juntos lo vivido valorando la participación de cada niño y niña.\\nGuardamos los implementos en su lugar cantando en equipo.`
    ];
    cierres = [
      `CIERRE: ¿Qué movimiento o paso te gustó más en «${{t}}»? ¿Cómo se sintió tu cuerpo al jugar y al relajarte? ¿Fue fácil o difícil seguir el ritmo?`,
      `CIERRE: ¿Con qué materiales jugamos hoy en «${{t}}»? ¿Qué fue lo más divertido de movernos todos juntos? Nos damos un fuerte aplauso.`,
      `CIERRE: ¿Qué partes de nuestro cuerpo movimos en «${{t}}»? ¿Cómo cuidamos a nuestros compañeros? Ordenamos el espacio con alegría.`,
      `CIERRE: ¿Qué dibujaste sobre tu experiencia en «${{t}}»? ¿Te gustaría volver a realizar este juego? Felicitamos a todo el grupo.`
    ];
  }} else {{
    inicios = [
      `INICIO: La docente canta una canción corta motivadora para despertar las manitos creativas y dar inicio al taller «${{t}}».\\nLa docente saca de una caja mágica decorada los materiales, muestras y siluetas grandes preparados para hoy.\\nPregunta: ¿Conocen estos materiales? ¿Qué colores, formas y texturas tienen? ¿Qué creen que podemos crear o descubrir hoy en «${{t}}»?\\nHoy vamos a participar en «${{t}}»: exploraremos los materiales, seguiremos los pasos creativos y compartiremos nuestras obras.`,
      `INICIO: En asamblea entonamos una rima alegre mientras la docente descubre una bandeja sorpresa con los insumos del taller «${{t}}».\\nMostramos una lámina o modelo inspirador y dejamos que los niños observen cada elemento.\\nPregunta al grupo: ¿Para qué nos servirán estos materiales? ¿Cómo podemos combinarlos para realizar «${{t}}» cuidando nuestra aula?\\n¡Hoy pondremos en práctica toda nuestra imaginación y talento trabajando en equipo!`,
      `INICIO: Un títere artista llega al salón con una bolsa mágica llena de materiales coloridos para presentar el taller «${{t}}».\\nCantamos juntos una canción corta y observamos las piezas y herramientas que utilizaremos.\\nPregunta: ¿Qué les gustaría elaborar hoy en «${{t}}»? ¿Qué acuerdos de orden y cuidado practicaremos?\\n¡Manos listas para tocar, experimentar y crear con alegría!`,
      `INICIO: Nos reunimos en semicírculo y abrimos el 'Cofre de la Creatividad' preparado especialmente para «${{t}}».\\nLa docente muestra los materiales principales e invita a describirlos.\\nDialogamos: ¿Qué colores y formas vemos aquí? ¿Alguna vez han realizado algo parecido?\\nHoy disfrutaremos paso a paso de nuestro taller «${{t}}».`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan los materiales del taller a cada niño o grupo pequeño para desarrollar «${{t}}». ¡Exploren libremente los materiales! Tóquenlos, observen sus formas, colores y texturas.\\nLa docente observa y fomenta la verbalización: ¿Qué material estás usando? ¿Cómo lo vas a combinar o colocar?\\nLa docente orienta la actividad práctica paso a paso:\\na) Exploración y Selección: Cada niño elige y organiza en su mesa los elementos e insumos principales para «${{t}}».\\nb) Elaboración y Acción Creativa: Desarrollan paso a paso «${{t}}» experimentando, armando, pintando o clasificando con autonomía y apoyo afectuoso de la docente.\\nc) Detalles y Socialización en el Entorno: Completan los detalles finales de su trabajo, lo relacionan con su entorno de aula y dejan ordenado su espacio.\\nSe revisa lo que se logró: ¡Miren qué bien lo hicieron y qué creativos quedaron todos los trabajos de hoy!\\nCon las producciones terminadas, la docente y los niños arman una exposición o mural colectivo de «${{t}}» en la pizarra, nombrando lo que cada uno realizó.`,
      `DESARROLLO: Cada mesa recibe sus bandejas con insumos variados para experimentar libremente en «${{t}}».\\nLa docente acompaña con preguntas: ¿Qué colores o piezas elegiste? ¿Qué forma le estás dando a tu creación?\\nRealizamos la secuencia guiada del taller:\\na) Primer paso - Reconocimiento: Identificamos las características de cada material preparado para «${{t}}».\\nb) Segundo paso - Manos a la obra: Aplicamos la técnica o dinámica del taller combinando formas, colores y texturas con creatividad.\\nc) Tercer paso - Presentación grupal: Ubicamos nuestras creaciones en el panel del salón y compartimos cómo las hicimos.\\nCelebramos juntos el esfuerzo y cuidado de los materiales en cada mesa.\\nRecorremos nuestra pequeña galería felicitando el trabajo de todos nuestros amigos.`,
      `DESARROLLO: Se distribuyen los recursos en cada equipo invitando a manipularlos con curiosidad durante «${{t}}».\\nLa docente motiva la expresión oral: ¿Qué estás construyendo o decorando? ¿Por qué elegiste esos elementos?\\nAvanzamos por las tres etapas de la actividad:\\na) Organización de materiales: Clasificamos y preparamos las piezas o pinturas que vamos a emplear.\\nb) Desarrollo creativo: Elaboramos con entusiasmo «${{t}}», ayudándonos solidariamente entre compañeros.\\nc) Asociación y exhibición: Relacionamos lo creado con objetos o vivencias del aula y lo exponemos en la pizarra.\\nRevisamos con alegría todo lo logrado por el grupo.\\nNos brindamos un aplauso por mantener el salón limpio y ordenado.`,
      `DESARROLLO: Los niños reciben sus materiales individuales y grupales para dar vida al taller «${{t}}».\\nLa docente observa y conversa: ¿Qué paso estás realizando ahora? ¿Cómo te está quedando?\\nDesarrollamos la experiencia en tres momentos:\\na) Contacto inicial: Exploramos texturas, tamaños y posibilidades de los materiales entregados.\\nb) Creación paso a paso: Construimos, modelamos o pintamos nuestra propuesta de «${{t}}» al compás de música suave.\\nc) Mural colectivo: Integramos todos los trabajos en un rincón especial del aula nombrando cada elemento utilizado.\\nVerificamos juntos qué hermoso quedó nuestro mural del día.\\nGuardamos los materiales restantes cantando la canción del orden.`
    ];
    cierres = [
      `CIERRE: ¿Qué fue lo que más te gustó de «${{t}}»? ¿Qué materiales utilizaste para tu creación? ¿Fue fácil o difícil realizarlo hoy?`,
      `CIERRE: ¿Cómo te sentiste participando en el taller «${{t}}»? ¿Qué construiste o creaste con tus amigos? ¿A quién se lo mostrarás?`,
      `CIERRE: ¿Qué pasos seguimos hoy en «${{t}}»? ¿Cuál fue tu parte favorita del taller? Ordenamos el aula y nos felicitamos.`,
      `CIERRE: ¿Qué aprendimos y creamos hoy en «${{t}}»? ¿Te gustó compartir los materiales con tu equipo? Nos damos un fuerte aplauso.`
    ];
  }}

  const ini = inicios[v];
  const des = desarrollos[v];
  const cie = cierres[v];
  return {{
    inicio: ini,
    desarrollo: des,
    cierre: cie,
    bloque: `Taller: ${{t}}\\n${{ini}}\\n${{des}}\\n${{cie}}`,
  }};
}}

export function generateSessionEdge({{
  titulo,
  fecha = "",
  taller = "",
  edad = "4 años",
  nombre_proyecto = "",
  competencia_id = null,
  variant = 0,
}}) {{
  const tClean = String(titulo || "Sesión de Aprendizaje").trim();
  const tTaller = String(taller || "").trim();
  const tEdad = String(edad || "4 años").trim();
  const tProy = String(nombre_proyecto || "").trim();
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;

  const chosenComp = getCompetenciaById(competencia_id) || inferCompetencia(tClean, tTaller);
  const compId = String(chosenComp.id);
  const tplList = COMP_TEMPLATES[compId] || COMP_TEMPLATES["com_oral"];
  const tpl = tplList[v] || tplList[0];

  const repl = (str) => {{
    let s = String(str || "").replaceAll("__TITULO__", tClean).replaceAll("__EDAD__", tEdad);
    if (tProy) {{
      s = s.replaceAll("__PROYECTO__", tProy);
    }} else {{
      s = s.replaceAll(" en el marco del proyecto «__PROYECTO__»", "").replaceAll("__PROYECTO__", "");
    }}
    return s;
  }};

  const prop = repl(tpl.prop);
  const des = repl(tpl.des);
  const critList = (tpl.crit || []).map(repl);
  const evid = repl(tpl.evid);
  const preg = repl(tpl.preg || `¿Qué queremos descubrir y compartir hoy en «${{tClean}}»?`);
  const strictAct = repl(tpl.act || "");
  const recList = (tpl.rec || []).map(repl);

  const ctxMoments = contextualMomentsForTitle(tClean, tProy, compId, v);
  const cieEnriquecido = `Socialización y metacognición: ${{ctxMoments.cie}} Valoramos las evidencias de los niños y brindamos retroalimentación positiva.`;

  const partesSecuencia = [
    "NOS SALUDAMOS CON ALEGRÍA",
    "PARTICIPAMOS EN LAS ACTIVIDADES DIARIAS ESPERANDO MI TURNO",
    "(Asistencia, SS. HH., Oración, Calendario, ¿Cómo está el día hoy?, Estadística de la asistencia de los niños y niñas, Expresión oral: canciones, rimas, poesías, juegos verbales y conciencia fonológica)",
    "",
    "JUEGO COMPARTIENDO LOS MATERIALES (JUEGO LIBRE EN SECTORES):",
    "Organización: Los niños y niñas deciden en qué sector jugar, con quién y cómo organizarse.",
    "Ejecución o Desarrollo: Juegan libremente mientras la docente observa y acompaña con respeto.",
    "Orden: Mediante una canción guardan los materiales en armonía y dejan ordenado cada sector.",
    "Socialización: En asamblea comentan a qué jugaron, cómo lo hicieron y con quiénes compartieron.",
    "Representación y metacognición: Representan mediante dibujo o modelado su experiencia de juego.",
    "",
    "¡ATENCIÓN! ¡ES HORA DE APRENDER ALGO INTERESANTE!",
    `TÍTULO: ${{tClean.toUpperCase()}}`,
    "",
    "INICIO:",
    `Motivación:\\n${{ctxMoments.mot}}`,
    `Saberes previos:\\n${{ctxMoments.sab}}`,
    `Pregunta retadora:\\n${{preg}}`,
    `Propósito de la sesión:\\nLa docente comunica con entusiasmo: «Hoy trabajaremos '${{tClean}}'. ${{prop}}»`,
    "DUA: Se emplean apoyos visuales, material concreto y lenguaje gestual para favorecer múltiples formas de comprensión.",
    "",
    "DESARROLLO:",
    strictAct || ctxMoments.act,
    "DUA: Se respetan los ritmos y estilos de aprendizaje permitiendo expresarse de forma oral, gestual, manipulativa o gráfica.",
    "",
    "CIERRE:",
    cieEnriquecido,
    "",
    "COMAMOS ALIMENTOS NUTRITIVOS PARA CRECER SANOS Y FUERTES",
    "JUGAMOS EN EL PATIO RESPETÁNDONOS Y CUIDÁNDONOS",
  ];

  let tallerBloque = "";
  if (tTaller) {{
    const ctxT = contextualTallerForTitle(tTaller, tEdad, v);
    tallerBloque = ctxT.bloque;
    partesSecuencia.push("", `Taller: ${{tTaller}}`, ctxT.inicio, ctxT.desarrollo, ctxT.cierre);
    recList.push(`Materiales específicos para el taller «${{tTaller}}»`);
  }}

  partesSecuencia.push("", "ACTIVIDADES DE SALIDA");

  return {{
    fecha: String(fecha || "").trim(),
    titulo: tClean,
    taller: tTaller,
    taller_detalle: tallerBloque,
    competencia_id: compId,
    area: String(chosenComp.area),
    competencia: String(chosenComp.competencia),
    estandar: String(chosenComp.estandar),
    capacidades: (chosenComp.capacidades || []).map((c) => `• ${{c}}`).join("\\n"),
    procesos_didacticos: (chosenComp.procesos_didacticos || []).map((p) => p.paso).filter(Boolean),
    proposito: prop,
    desempeno: des,
    criterio_evaluacion: critList.map((c) => `• ${{c}}`).join("\\n"),
    evidencias: evid,
    secuencia_didactica: partesSecuencia.join("\\n"),
    recursos: recList.map((r) => `• ${{r}}`).join("\\n"),
    variant: v,
  }};
}}

export function generateSituacionEdge({{
  nombre_proyecto = "",
  edad = "4 años",
  titulos = [],
  variant = 0,
}}) {{
  const proy = String(nombre_proyecto || "NUESTRO PROYECTO DE APRENDIZAJE").trim();
  const muestra = (titulos || [])
    .map((t) => String(t || "").trim())
    .filter(Boolean)
    .slice(0, 6)
    .join(", ");
  const actRef = muestra || "juegos cooperativos, cuentos, canciones, indagaciones y talleres artísticos";
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;

  const variants = [
    `En el aula de ${{edad}}, durante las actividades cotidianas y el juego libre en sectores, los niños y las niñas muestran gran curiosidad, entusiasmo e interés por participar en experiencias vinculadas a «${{proy}}» (${{actRef}}), compartiendo espontáneamente sus ideas, escuchando a sus compañeros y fortaleciendo los lazos de amistad y sana convivencia.\\n\\nFrente a este interés del grupo, nos planteamos los siguientes retos pedagógicos: ¿Qué sabemos acerca de «${{proy}}» y qué nos gustaría descubrir? ¿Cómo podemos organizarnos para participar todos respetando nuestras cualidades y diferencias? ¿Qué actividades creativas realizaremos juntos para aprender y celebrar?\\n\\nA partir de estas preguntas retadoras, los niños y las niñas protagonizarán experiencias lúdicas, comunicativas, artísticas, motrices y matemáticas que potenciarán su expresión oral, comprensión de textos, autonomía, empatía y resolución de problemas con material concreto.`,
    `Los niños y las niñas de ${{edad}} dialogan con alegría durante la asamblea matutina sobre sus vivencias familiares y del jardín, surgiendo su motivación por explorar el proyecto «${{proy}}». Se observa que disfrutan trabajar en equipo, hacer preguntas curiosas y expresarse a través del juego, el arte y el movimiento en actividades como: ${{actRef}}.\\n\\nAnte esta situación significativa, proponemos las siguientes preguntas movilizadoras: ¿Cómo podemos planificar juntos nuestro proyecto «${{proy}}»? ¿De qué manera podemos expresar nuestras emociones, talentos e ideas para que todos se sientan valorados e incluidos? ¿Cómo compartiremos con la comunidad educativa lo aprendido?\\n\\nDurante el desarrollo de la experiencia, movilizarán competencias de Comunicación, Personal Social, Matemática, Psicomotricidad y Ciencia y Tecnología en un clima afectivo, inclusivo y lleno de disfrute.`,
    `En nuestra aula de ${{edad}}, se ha identificado la oportunidad de fortalecer la expresión oral, el trabajo colaborativo, el pensamiento matemático y la creatividad partiendo de los intereses genuinos de los niños y las niñas en torno a «${{proy}}». Durante los momentos de recreo y asamblea, comentan con entusiasmo sobre ${{actRef}}, deseando ser protagonistas de sus propios descubrimientos.\\n\\nPor ello, asumimos como grupo los siguientes desafíos: ¿Qué actividades divertidas podemos realizar en «${{proy}}»? ¿Qué acuerdos de buen trato necesitamos practicar para jugar, investigar y crear en armonía? ¿Cómo presentaremos nuestras producciones y cuentos creados en clase?\\n\\nEsta experiencia de aprendizaje integrará el enfoque de derechos, inclusión y orientación al bien común del CNEB (MINEDU), garantizando aprendizajes vivenciales mediante el juego simbólico y la manipulación de materiales concretos.`,
    `Durante las primeras conversaciones de la semana en el aula de ${{edad}}, los niños y las niñas manifestaron gran emoción e iniciativa frente a la temática «${{proy}}», planteando ideas creativas para desarrollar experiencias como ${{actRef}}. Asimismo, se evidencia la importancia de seguir afianzando la escucha activa, la autonomía, el conteo vivencial y la producción de textos a su manera.\\n\\nEn este contexto, planteamos los retos que guiarán nuestra aventura pedagógica: ¿Qué queremos lograr con nuestro proyecto «${{proy}}»? ¿Cómo resolveremos juntos los juegos matemáticos, lecturas de imágenes y talleres del aula? ¿Qué mensaje construiremos para nuestras familias y compañeros?\\n\\nA través de sesiones dinámicas y atención a la diversidad (DUA), cada niño y niña construirá aprendizajes significativos desarrollando seguridad, identidad, expresión artística y habilidades comunicativas.`
  ];
  return variants[v];
}}
"""
    (functions_dir / "_educaEngine.js").write_text(engine_js, encoding="utf-8")
    # Versión clásica (sin export) para ejecutar el motor en el navegador
    names = [
        "COMPETENCIAS_INICIAL", "COMPETENCIAS_SUMMARY", "DEFAULT_TEMPLATE_PARSED", "COMP_TEMPLATES",
        "normText", "getCompetenciaById", "inferCompetencia", "contextualMomentsForTitle",
        "contextualTallerForTitle", "generateSessionEdge", "generateSituacionEdge",
    ]
    classic = engine_js.replace("export const ", "const ").replace("export function ", "function ")
    classic = "(function(){\n" + classic + "\nwindow.EDUCA_ENGINE={" + ",".join(names) + "};\n})();\n"
    (ROOT / "static" / "educa_engine.js").write_text(classic, encoding="utf-8")
    shutil.copyfile(ROOT / "static" / "index.html", ROOT / "index.html")
    shutil.copyfile(ROOT / "static" / "favicon.ico", ROOT / "favicon.ico")
    shutil.copyfile(tpl_path, ROOT / "static" / "template.docx")
    print("Generado functions/_educaEngine.js y sincronizado index.html + static/template.docx")


if __name__ == "__main__":
    build_edge_engine()
