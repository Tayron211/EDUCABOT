"""
Motor híbrido ultra-rápido de generación pedagógica para Educación Inicial (MINEDU Perú):
1. Modo Instantáneo Local ('instant:minedu'): < 0.1s por sesión con múltiples variantes pedagógicas
   (permite regenerar propuestas distintas para cada sesión y situación significativa 100% offline).
2. Modo Ollama Local Rápido ('educa-rapido:latest'): streaming en vivo + respaldo automático.
3. Modo Turbo Cloud Gratuito ('groq:llama-3.3-70b'): modelo 70B con respaldo automático.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Any, AsyncGenerator, Dict, List, Optional

import httpx

from app.curriculum import (
    get_competencia_by_id,
    infer_competencia,
)

OLLAMA_BASE_URL = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434").rstrip("/")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
CONFIG_PATH = Path(__file__).resolve().parent.parent / ".educa_config.json"
PHYSICAL_THREADS = max(2, (os.cpu_count() or 4) // 2)


def load_local_config() -> Dict[str, str]:
    if CONFIG_PATH.exists():
        try:
            return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_local_config(cfg: Dict[str, str]) -> None:
    current = load_local_config()
    current.update(cfg)
    CONFIG_PATH.write_text(json.dumps(current, indent=2), encoding="utf-8")


def get_groq_api_key() -> str:
    return (os.environ.get("GROQ_API_KEY") or load_local_config().get("groq_api_key") or "").strip()


def is_ollama_running(timeout: float = 2.0) -> bool:
    try:
        r = httpx.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=timeout)
        return r.status_code == 200
    except Exception:
        return False


def ensure_ollama_running(wait_seconds: float = 10.0) -> bool:
    if is_ollama_running():
        return True

    creationflags = 0
    if os.name == "nt":
        creationflags = subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS

    try:
        subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags,
        )
    except Exception:
        return False

    deadline = time.time() + wait_seconds
    while time.time() < deadline:
        if is_ollama_running(timeout=1.5):
            return True
        time.sleep(0.4)
    return False


def list_models() -> List[Dict[str, Any]]:
    models: List[Dict[str, Any]] = [
        {
            "name": "instant:minedu",
            "size_gb": 0.0,
            "label": "⚡ Instantáneo MINEDU — Sin espera (0.1 seg · Offline)",
        }
    ]

    if get_groq_api_key():
        models.append(
            {
                "name": "groq:llama-3.3-70b-versatile",
                "size_gb": 0.0,
                "label": "🚀 Groq Llama 3.3 70B — Turbo Gratis (1.5 seg · Nube)",
            }
        )

    if is_ollama_running(timeout=0.5):
        try:
            r = httpx.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=1.5)
            r.raise_for_status()
            raw_models = r.json().get("models", [])
            names_present = {m.get("name", "") for m in raw_models}

            skip_names = set()
            if "educa-rapido:latest" in names_present:
                skip_names.add("qwen2.5:1.5b")
                skip_names.add("qwen2.5:3b")
            if "educa-inicial:latest" in names_present:
                skip_names.add("gemma3:4b")

            def _rank(m_item: Dict[str, Any]) -> int:
                n = m_item.get("name", "")
                if n.startswith("educa-rapido"):
                    return 0
                if n.startswith("educa-inicial"):
                    return 1
                return 2

            for m in sorted(raw_models, key=_rank):
                name = m.get("name", "")
                if name in skip_names:
                    continue
                size_gb = round((m.get("size", 0) or 0) / (1024**3), 2)
                if name.startswith("educa-rapido"):
                    lbl = f"🤖 IA Local Rápida — Ollama (~35s · {size_gb} GB)"
                elif name.startswith("educa-inicial"):
                    lbl = f"🧠 IA Local Profunda — Ollama (~2m · {size_gb} GB)"
                else:
                    lbl = f"💻 {name} ({size_gb} GB)"
                models.append(
                    {
                        "name": name,
                        "size_gb": size_gb,
                        "label": lbl,
                    }
                )
        except Exception:
            pass

    return models


async def warmup_model(model: str) -> bool:
    if not model or model.startswith("instant:") or model.startswith("groq:"):
        return True
    if not is_ollama_running():
        ensure_ollama_running(wait_seconds=6.0)
    try:
        async with httpx.AsyncClient(timeout=35.0) as client:
            ps_resp = await client.get(f"{OLLAMA_BASE_URL}/api/ps")
            if ps_resp.status_code == 200:
                for active in ps_resp.json().get("models", []):
                    active_name = active.get("name", "")
                    if active_name and active_name != model:
                        await client.post(
                            f"{OLLAMA_BASE_URL}/api/generate",
                            json={"model": active_name, "prompt": "", "keep_alive": 0},
                        )

            await client.post(
                f"{OLLAMA_BASE_URL}/api/generate",
                json={
                    "model": model,
                    "prompt": "",
                    "keep_alive": "30m",
                    "options": {"num_ctx": 768, "num_thread": PHYSICAL_THREADS},
                },
            )
        return True
    except Exception:
        return False


def _parse_tagged_output(text: str) -> Dict[str, Any]:
    """Parsea líneas 'ETIQUETA: valor' sin sobrecarga de JSON en CPU."""
    fields: Dict[str, str] = {}
    current_key: Optional[str] = None

    key_aliases = {
        "PROPOSITO": "prop",
        "PROPÓSITO": "prop",
        "DESEMPENO": "des",
        "DESEMPEÑO": "des",
        "CRITERIOS": "crit",
        "CRITERIO": "crit",
        "EVIDENCIA": "evid",
        "EVIDENCIAS": "evid",
        "MOTIVACION": "mot",
        "MOTIVACIÓN": "mot",
        "SABERES": "sab",
        "SABERES PREVIOS": "sab",
        "ACTIVIDAD": "act",
        "DESARROLLO": "act",
        "CIERRE": "cie",
        "TALLER_INICIO": "tal_ini",
        "TALLER INICIO": "tal_ini",
        "TALLER_DESARROLLO": "tal_des",
        "TALLER DESARROLLO": "tal_des",
        "TALLER_CIERRE": "tal_cie",
        "TALLER CIERRE": "tal_cie",
        "TALLER": "tal",
        "RECURSOS": "rec",
        "MATERIALES": "rec",
    }

    for raw_line in (text or "").splitlines():
        line = raw_line.strip().strip("*#- ")
        if not line:
            continue
        m = re.match(r"^([A-ZÁÉÍÓÚÑ0-9_ ]{4,18})\s*:\s*(.*)$", line, flags=re.IGNORECASE)
        if m:
            k_upper = m.group(1).strip().upper()
            mapped = key_aliases.get(k_upper)
            if mapped:
                current_key = mapped
                val = m.group(2).strip()
                fields[current_key] = f"{fields[current_key]} {val}".strip() if current_key in fields else val
                continue
        if current_key:
            fields[current_key] = f"{fields[current_key]} {line}".strip()

    crit_str = fields.get("crit", "")
    crit_list = [
        re.sub(r"^(?:c|criterio)\s*\d*\s*[:.-]\s*", "", c.strip("•-;. "), flags=re.IGNORECASE)
        for c in re.split(r"\||\n|;|(?=\bcriterio\s*\d+\s*:)", crit_str, flags=re.IGNORECASE)
        if c.strip("•-;. ")
    ]

    rec_str = fields.get("rec", "")
    rec_list = [
        re.sub(r"^r\d+\s*[:.-]\s*", "", r.strip("•-;, "), flags=re.IGNORECASE)
        for r in re.split(r",|\||\n|;", rec_str)
        if r.strip("•-;, ")
    ]

    return {
        "prop": fields.get("prop", ""),
        "des": fields.get("des", ""),
        "crit": crit_list[:4],
        "evid": fields.get("evid", ""),
        "mot": fields.get("mot", ""),
        "sab": fields.get("sab", ""),
        "act": fields.get("act", ""),
        "cie": fields.get("cie", ""),
        "tal": fields.get("tal", ""),
        "tal_ini": fields.get("tal_ini", ""),
        "tal_des": fields.get("tal_des", ""),
        "tal_cie": fields.get("tal_cie", ""),
        "rec": rec_list[:6],
    }


def _contextual_taller_for_title(
    taller_titulo: str,
    edad: str,
    variant: int = 0,
) -> Dict[str, str]:
    """
    Genera INICIO, DESARROLLO (con subapartados a), b), c) + cierre lúdico) y CIERRE
    completos y estructurados a partir del título del Taller (siguiendo el formato oficial MINEDU).
    """
    t = (taller_titulo or "").strip()
    if not t:
        return {"inicio": "", "desarrollo": "", "cierre": "", "bloque": ""}

    tl = t.lower()
    v = abs(int(variant or 0)) % 4

    # 1. Figuras geométricas / formas
    if any(k in tl for k in ("figura", "geométric", "geometric", "forma", "círculo", "circulo", "cuadrado", "triángulo", "triangulo")):
        inicios = [
            (
                "INICIO: La docente canta una canción corta que represente al Círculo (que rueda como el sol) y al Cuadrado (que tiene cuatro lados).\n"
                "La docente saca de una bolsa mágica, figuras grandes de círculo y cuadrado.\n"
                "Cuento/Canción, Figuras grandes de círculo y cuadrado. Pregunta ¿Conocen estas figuras? ¿Cómo se llama esta (círculo)? ¿Y esta (cuadrado)? ¿Qué cosas en nuestra aula se parecen a un círculo? ¿Y a un cuadrado?\n"
                "Hoy vamos a jugar con estas formas. Vamos a tocarlas, a nombrarlas y a buscar todo lo que se les parezca. ¡Seremos detectives de formas!"
            ),
            (
                f"INICIO: La docente entona una rima musical sobre las formas geométricas mientras muestra un cofre colorido para el taller «{t}».\n"
                "Saca del cofre siluetas grandes de círculo, cuadrado y triángulo de colores vivos.\n"
                "Pregunta al grupo: ¿Cómo se llaman estas figuras? ¿Cuántas esquinas o lados tienen? ¿Qué juguetes del salón tienen estas formas?\n"
                f"Hoy participaremos en el taller «{t}»: exploraremos las figuras, las clasificaremos y construiremos creaciones divertidas."
            ),
            (
                f"INICIO: Con ayuda de un títere explorador y una pandereta, cantamos la canción de las formas para iniciar «{t}».\n"
                "La docente presenta en la alfombra figuras gigantes de microporoso.\n"
                "Dialogamos: ¿Qué diferencias observan entre la figura que rueda y la que tiene lados rectos? ¿Dónde las hemos visto antes?\n"
                "¡Hoy jugaremos a clasificar, agrupar y armar figuras creativas con todo nuestro equipo!"
            ),
            (
                f"INICIO: La docente presenta una 'Caja Sensorial de las Formas' e invita a descubrir qué objetos guarda para «{t}».\n"
                "Al sacar las figuras grandes, cantamos una melodía corta describiendo sus bordes y colores.\n"
                "Pregunta: ¿Qué figura es esta? ¿Qué objetos de nuestra aula o lonchera tienen la misma forma?\n"
                f"Hoy vamos a divertirnos en «{t}» tocando, agrupando y creando figuras en equipo."
            ),
        ]
        desarrollos = [
            (
                "DESARROLLO: Se entregan sets de figuras pequeñas (círculos, cuadrados y algún triángulo) a cada niño o grupo pequeño. ¡Jueguen libremente con las formas! Tóquenlas, volteen, pónganlas una encima de la otra, construyan.\n"
                "La docente observa y fomenta la verbalización: ¿Qué estás tocando? ¿Esa es redonda o tiene puntas?\n"
                "La docente dirige la actividad hacia la clasificación, usando las siluetas grandes en el piso:\n"
                "a) Identificación de la Figura: ¡Solo vamos a buscar los CÍRCULOS! ¡Rápidos, círculos, círculos! Pongan todos sus círculos en la silueta grande del círculo. (Se refuerza el nombre y la forma).\n"
                "b) Identificación del Cuadrado: Se repite la acción con el CUADRADO.\n"
                "c) Asociación al Entorno: Ahora, busquen un objeto en el aula que sea un cuadrado (ej. un libro, una caja) y pónganlo en el clasificador de cuadrados.\n"
                "Se revisa lo que se logró: ¡Miren qué bien lo hicieron! ¡Aquí tenemos todos los círculos y aquí todos los cuadrados!\n"
                "Con las figuras grandes, la docente y los niños construyen un robot o una casa en la pizarra, nombrando cada figura que utilizan."
            ),
            (
                f"DESARROLLO: Se reparten bandejas con piezas geométricas de distintos tamaños y colores a cada mesa para desarrollar «{t}». Los niños manipulan y exploran libremente sus bordes.\n"
                "La docente acompaña preguntando: ¿Cuántos lados tiene la pieza que elegiste? ¿Qué podemos armar si las juntamos?\n"
                "Luego organizamos el juego guiado en el centro del salón:\n"
                "a) Reconocimiento y Agrupación: A la señal de la pandereta, agrupamos todas las figuras redondas dentro del aro amarillo nombrando su forma.\n"
                "b) Clasificación por Lados: Ubicamos los cuadrados y triángulos en sus siluetas correspondientes comparando sus esquinas.\n"
                "c) Búsqueda de Detectives: Cada niño relaciona su figura con un objeto real del aula (reloj, ventana, bloque, mesa) y lo muestra al grupo.\n"
                "Revisamos juntos nuestras colecciones celebrando los aciertos de cada equipo.\n"
                "Finalmente, armamos en un papelote un tren o cohete colectivo combinando las figuras geométricas trabajadas."
            ),
            (
                f"DESARROLLO: Cada niño recibe bloques lógicos, cintas y figuras de cartulina para explorar libremente en «{t}».\n"
                "La docente motiva el diálogo: ¿Cómo se siente el borde de esta figura? ¿Cuál es más grande o pequeña?\n"
                "Pasamos a la dinámica grupal con caminos y siluetas en el piso:\n"
                "a) Exploración de la primera forma: Caminamos sobre el contorno del CÍRCULO gigante y colocamos dentro todas las fichas circulares.\n"
                "b) Exploración de la segunda forma: Recorremos las líneas rectas del CUADRADO y agrupamos las piezas de cuatro lados iguales.\n"
                "c) Relación con objetos cotidianos: Identificamos en el salón objetos que tengan estas formas y los asociamos con nuestras tarjetas.\n"
                "Verificamos en asamblea cómo quedaron clasificadas todas las figuras.\n"
                "En parejas construyen un paisaje, casita o personaje pegando figuras geométricas en su hoja."
            ),
            (
                f"DESARROLLO: Entregamos piezas de tangram infantil y siluetas geométricas para que los niños jueguen y armen libremente en «{t}».\n"
                "La docente observa y pregunta: ¿Qué figuras estás combinando? ¿Cuál tiene líneas curvas y cuál tiene puntas?\n"
                "Realizamos la actividad estructurada por estaciones:\n"
                "a) Estación de Círculos: Seleccionan y encajan todos los círculos según su tamaño verbalizando su nombre.\n"
                "b) Estación de Cuadrados y Triángulos: Clasifican las figuras de lados rectos colocándolas en el tablero del aula.\n"
                "c) Conexión con el Aula: Nombran objetos del entorno escolar que coinciden con cada silueta del clasificador.\n"
                "Observamos el tablero completo y aplaudimos el trabajo de los equipos.\n"
                "Entre todos armamos una figura creativa gigante en la pizarra mencionando cada forma utilizada."
            ),
        ]
        cierres = [
            "CIERRE: ¿Qué figura te gustó más, el círculo o el cuadrado? ¿Qué construiste con las figuras? ¿Fue fácil o difícil encontrar las formas en el aula?",
            f"CIERRE: ¿Qué figuras descubrimos hoy en el taller «{t}»? ¿Qué personaje o construcción armamos juntos en la pizarra? ¿Cómo nos sentimos al jugar?",
            f"CIERRE: ¿Cuál fue tu forma favorita durante «{t}»? ¿Qué objetos del salón se parecían a nuestras figuras? Ordenamos los materiales cantando.",
            f"CIERRE: ¿Cómo agrupamos las figuras hoy en «{t}»? ¿Qué fue lo más divertido de ser detectives de formas? Nos felicitamos con un fuerte aplauso.",
        ]

    # 2. Mini chef / recetas / brochetas / preparación de alimentos
    elif any(k in tl for k in ("chef", "receta", "cocina", "brocheta", "fruta", "ensalada", "preparamos", "alimento", "nutritiv")):
        inicios = [
            (
                f"INICIO: La docente recibe a los niños con gorrito de cocinero y canta una canción corta sobre los alimentos ricos y saludables para iniciar el taller «{t}».\n"
                "La docente saca de una canasta cubierta con un mantel mágico los ingredientes utensilios seguros y un recetario ilustrado.\n"
                "Pregunta: ¿Conocen estos ingredientes? ¿Qué colores, aromas y formas tienen? ¿Qué creen que prepararemos hoy como pequeños chefs?\n"
                f"Hoy vamos a participar en «{t}»: nos lavaremos las manos, seguiremos los pasos de la receta y prepararemos algo delicioso."
            ),
            (
                f"INICIO: Con una canción alegre del 'Mini Chef', la docente presenta en asamblea una bandeja sorpresa con los insumos para «{t}».\n"
                "Mostramos en la pizarra el cartel con pictogramas de la receta del día.\n"
                "Dialogamos: ¿Qué ingredientes observamos? ¿Por qué es importante lavarnos bien las manos antes de preparar alimentos?\n"
                f"¡Hoy seremos grandes cocineros en «{t}», combinando sabores, colores y contando cada ingrediente!"
            ),
            (
                f"INICIO: Un títere cocinero visita el aula con su cucharón y una caja de ingredientes frescos para el taller «{t}».\n"
                "Los niños observan y huelen los insumos mientras leemos las imágenes del recetario.\n"
                "Pregunta: ¿Qué ingrediente va primero? ¿Qué utensilios utilizaremos con cuidado?\n"
                f"Hoy prepararemos paso a paso «{t}» trabajando con higiene, orden y alegría."
            ),
            (
                f"INICIO: Nos colocamos nuestros mandiles y gorros de chef cantando una rima corta para comenzar «{t}».\n"
                "La docente descubre los recipientes con ingredientes sobre la mesa principal.\n"
                "Pregunta: ¿De qué color y textura es cada ingrediente? ¿Han preparado algo parecido en casa?\n"
                f"¡Manos limpias y listas para crear y degustar en nuestro taller «{t}»!"
            ),
        ]
        desarrollos = [
            (
                f"DESARROLLO: Con las manos limpias, se entregan platos, utensilios seguros e ingredientes por mesa para desarrollar «{t}». Los niños observan sus colores, olores y texturas.\n"
                "La docente acompaña y fomenta la verbalización: ¿Qué ingrediente estás tomando? ¿Es suave, dulce, grande o pequeño?\n"
                "La docente guía la preparación paso a paso siguiendo el cartel de la receta:\n"
                "a) Reconocimiento y Selección: Identificamos y seleccionamos los ingredientes limpios colocándolos en orden sobre nuestra bandeja.\n"
                "b) Preparación y Combinación: Pelamos, trozamos o ensartamos con cuidado cada porción siguiendo la secuencia y contando las cantidades.\n"
                "c) Presentación Creativa: Decoramos nuestro plato de forma divertida y dejamos limpia y ordenada nuestra mesa de trabajo.\n"
                "Se revisa lo que logramos: ¡Miren qué coloridos y apetitosos quedaron nuestros platos de hoy!\n"
                "En asamblea agradecemos los alimentos y degustamos juntos nuestra preparación compartiendo con alegría."
            ),
            (
                f"DESARROLLO: Cada equipo recibe sus recipientes e insumos para elaborar «{t}» respetando los acuerdos de higiene y cuidado.\n"
                "La docente conversa con las mesas: ¿Cuántos trozos pusiste? ¿Qué sabor y color tiene este alimento?\n"
                "Seguimos la secuencia práctica del taller:\n"
                "a) Paso 1 - Alistamos los insumos: Nombramos cada ingrediente del recetario y verificamos que todos tengan sus utensilios.\n"
                "b) Paso 2 - Manos a la receta: Combinamos, mezclamos o armamos nuestra preparación de «{t}» con autonomía.\n"
                "c) Paso 3 - Decoración y degustación: Presentamos nuestra creación culinaria, limpiamos nuestro espacio y compartimos la degustación.\n"
                "Celebramos lo bien que siguieron cada indicación de la receta.\n"
                "Los niños comentan con entusiasmo los sabores y texturas que descubrieron al probar su preparación."
            ),
            (
                f"DESARROLLO: Se distribuyen los ingredientes y utensilios infantiles en cada mesa para iniciar la experiencia de «{t}».\n"
                "La docente motiva a describir lo que hacen: ¿Qué estás mezclando primero? ¿Cómo huele nuestra preparación?\n"
                "Desarrollamos la actividad en tres momentos guiados:\n"
                "a) Exploración sensorial: Observan colores, formas y aromas de los ingredientes naturales.\n"
                "b) Elaboración paso a paso: Siguen los pictogramas de la receta para armar «{t}» con coordinación y cuidado.\n"
                "c) Compartir saludable: Muestran su plato terminado a sus compañeros y disfrutan juntos de lo preparado.\n"
                "Felicitamos el orden, la limpieza y la colaboración de todos los pequeños chefs.\n"
                "Dibujan o comentan en la pizarra los ingredientes que utilizaron hoy."
            ),
            (
                f"DESARROLLO: Con nuestros gorros puestos, recibimos los materiales e insumos del taller «{t}».\n"
                "La docente pregunta mientras acompaña: ¿Qué paso sigue ahora según nuestra receta ilustrada?\n"
                "Avanzamos ordenadamente en la preparación:\n"
                "a) Identificación de ingredientes: Nombramos y agrupamos los insumos que necesitamos en nuestro plato.\n"
                "b) Acción de mini chefs: Preparamos con cuidado y creatividad «{t}», ayudándonos entre compañeros de mesa.\n"
                "c) Orden y degustación: Guardamos los utensilios, limpiamos las mesas y saboreamos con alegría lo preparado.\n"
                "Observamos el resultado final destacando la participación autónoma de cada niño y niña.\n"
                "Brindamos un aplauso grupal a todos los cocineros del salón."
            ),
        ]
        cierres = [
            f"CIERRE: ¿Qué ingrediente te gustó más en «{t}»? ¿Qué pasos seguimos para prepararlo? ¿Fue fácil o difícil ser mini chefs hoy?",
            f"CIERRE: ¿Cómo nos sentimos preparando «{t}»? ¿Qué sabores y colores descubrimos? ¿Con quién prepararemos esta receta en casa?",
            f"CIERRE: ¿Qué hicimos primero y qué hicimos al final en «{t}»? ¿Por qué fue importante lavarnos las manos? Ordenamos el aula con alegría.",
            f"CIERRE: ¿Qué fue lo que más disfrutaste del taller «{t}»? ¿Te gustó compartir con tus amigos? Nos despedimos con un fuerte aplauso.",
        ]

    # 3. Letras / vocales / trazos / lectura-escritura en taller
    elif any(k in tl for k in ("vocal", "letra", "nombre", "trazo", "rima", "cuento", "lectura", "palabra")):
        inicios = [
            (
                f"INICIO: La docente canta una canción rítmica corta y presenta una 'Maleta Mágica' con siluetas grandes e imágenes para el taller «{t}».\n"
                "Saca de la maleta tarjetas ilustradas y letras/siluetas en relieve.\n"
                f"Pregunta: ¿Conocen este sonido o imagen? ¿Cómo empieza esta palabra? ¿Qué objetos o nombres de amigos del aula se relacionan con «{t}»?\n"
                "Hoy vamos a jugar con los sonidos, trazos e imágenes: ¡los tocaremos, los nombraremos y crearemos con alegría!"
            ),
            (
                f"INICIO: Con ayuda de un títere lector y una pandereta, entonamos una rima divertida alusiva a «{t}».\n"
                "La docente muestra en la pizarra figuras grandes y carteles coloridos del taller.\n"
                "Dialogamos: ¿Qué observamos en las láminas? ¿Cómo suena cuando lo pronunciamos todos juntos?\n"
                f"¡Hoy seremos exploradores de palabras y trazos en nuestro taller «{t}»!"
            ),
            (
                f"INICIO: La docente abre un sobre gigante decorado con estrellas que trae las pistas visuales de «{t}».\n"
                "Cantamos una melodía corta acompañando con palmadas rítmicas.\n"
                "Pregunta al grupo: ¿Qué imágenes empiezan igual? ¿Cómo podemos trazar su forma en el aire con nuestro dedito?\n"
                f"Hoy jugaremos en equipo a descubrir, clasificar y decorar en «{t}»."
            ),
            (
                f"INICIO: Nos reunimos en semicírculo frente al cartel interactivo del taller «{t}».\n"
                "La docente saca de una caja sorpresa objetos reales y tarjetas grandes.\n"
                "Pregunta: ¿Cómo se llama cada objeto? ¿Qué tienen en común? ¿Quién se anima a señalarlo?\n"
                f"¡Vamos a divertirnos explorando y creando juntos en «{t}»!"
            ),
        ]
        desarrollos = [
            (
                f"DESARROLLO: Se entregan tarjetas ilustradas, letras móviles y bandejas sensoriales a cada mesa para explorar libremente en «{t}».\n"
                "La docente observa y fomenta la verbalización: ¿Qué imagen tienes ahí? ¿Cómo suena al inicio y qué forma tiene su trazo?\n"
                "La docente guía la actividad lúdica en tres pasos:\n"
                f"a) Vivenciación y Sonido: Pronunciamos juntos las palabras clave de «{t}» y trazamos su forma gigante en el aire y en el piso.\n"
                "b) Clasificación con Imágenes: Buscamos entre las tarjetas todas las figuras que corresponden al tema y las ubicamos en la silueta grande de la pizarra.\n"
                "c) Asociación y Creación: Relacionamos lo aprendido con nombres u objetos del aula y decoramos nuestra ficha con bolitas de papel crepé, plastilina o crayolas.\n"
                "Se revisa lo que se logró: ¡Miren cuántas palabras e imágenes descubrimos y qué lindos quedaron nuestros trabajos!\n"
                "Con las tarjetas grandes armamos juntos un mural colectivo en la pizarra nombrando cada elemento."
            ),
            (
                f"DESARROLLO: Cada niño recibe material concreto (plastilina, lanas, tarjetas y plantillas) para experimentar en «{t}».\n"
                "La docente acompaña preguntando: ¿Cómo estás formando tu trazo o figura? ¿Qué palabras recuerdas?\n"
                "Desarrollamos la secuencia guiada del taller:\n"
                "a) Reconocimiento táctil: Recorremos con el dedo índice las siluetas en relieve y bandejas con sémola.\n"
                "b) Juego de agrupación: Agrupamos en el panel del salón las imágenes que pertenecen a «{t}».\n"
                "c) Producción gráfica: Modelamos con plastilina o decoramos con témperas y colores nuestra creación del día.\n"
                "Observamos el panel terminado y aplaudimos los logros de cada grupo.\n"
                "Socializamos en asamblea las palabras e imágenes aprendidas."
            ),
            (
                f"DESARROLLO: Repartimos juegos de tarjetas, sellos y hojas creativas en cada grupo pequeño para trabajar «{t}».\n"
                "La docente motiva el diálogo: ¿Qué figura encontraste? ¿A qué palabra del salón se parece?\n"
                "Organizamos la dinámica paso a paso:\n"
                "a) Identificación sonora y visual: Reconocemos el sonido y la forma principal jugando con palmadas.\n"
                "b) Búsqueda rápida: Cada equipo selecciona las imágenes correctas y las pega dentro del cartel clasificador.\n"
                "c) Decoración artística: Pintamos y trazamos en nuestra hoja aplicando técnicas gráfico-plásticas.\n"
                "Revisamos en plenaria todas las tarjetas clasificadas.\n"
                "Colocamos nuestras hojas decoradas en el mural exhibidor del aula."
            ),
            (
                f"DESARROLLO: Se entregan materiales lúdicos y tarjetas léxicas por mesa para explorar «{t}».\n"
                "La docente fomenta la participación: ¿Qué descubriste en tu tarjeta? ¿Cómo lo representamos?\n"
                "Realizamos las tres acciones del taller:\n"
                "a) Juego en el piso: Caminamos sobre el trazo o silueta gigante dibujada con cinta en el salón.\n"
                "b) Asociación de tarjetas: Emparejamos cada símbolo o palabra con su ilustración correspondiente.\n"
                "c) Expresión personal: Decoramos libremente nuestra plantilla con crayolas, stickers y papel lustre.\n"
                "Verificamos juntos lo aprendido celebrando con entusiasmo.\n"
                "Leemos en coro el cartel completo que armamos en la pizarra."
            ),
        ]
        cierres = [
            f"CIERRE: ¿Qué fue lo que más te gustó del taller «{t}»? ¿Qué palabras o figuras descubrimos hoy? ¿Fue fácil o difícil encontrarlas en el aula?",
            f"CIERRE: ¿Cómo decoraste tu trabajo en «{t}»? ¿Qué sonidos o trazos practicamos juntos? Guardamos los materiales en orden.",
            f"CIERRE: ¿Qué imagen te gustó más durante «{t}»? ¿Qué le contarás en casa sobre lo que hiciste hoy? Nos damos un aplauso.",
            f"CIERRE: ¿Cómo trabajamos en equipo durante «{t}»? ¿Qué aprendimos con las tarjetas y juegos? Felicitamos a todos con cariño.",
        ]

    # 4. Psicomotricidad / danza / baile / música / ritmo
    elif any(k in tl for k in ("danza", "baile", "música", "musica", "ritmo", "psicomot", "motor", "cuerpo", "movimiento", "circuito", "juego")):
        inicios = [
            (
                f"INICIO: La docente invita a los niños a formar una ronda y canta una canción dinámica de calentamiento para iniciar el taller «{t}».\n"
                "Saca de un baúl colorido pañuelos, cintas, aros o instrumentos de percusión.\n"
                "Pregunta: ¿Conocen estos materiales? ¿Qué movimientos o sonidos podemos hacer con ellos? ¿Cómo cuidaremos nuestro cuerpo y el de nuestros amigos al movernos?\n"
                f"Hoy vamos a disfrutar del taller «{t}»: nos moveremos al ritmo de la música, jugaremos en equipo y expresaremos toda nuestra alegría."
            ),
            (
                f"INICIO: Escuchamos una melodía alegre y descubrimos en el centro del espacio los materiales preparados para «{t}».\n"
                "La docente muestra cómo suenan o se mueven las cintas, aros y panderetas.\n"
                "Pregunta al grupo: ¿Cómo podemos desplazarnos cuando la música suena rápido o lento? ¿Qué acuerdos de cuidado respetaremos?\n"
                f"¡Hoy participaremos con entusiasmo y energía en «{t}»!"
            ),
            (
                f"INICIO: Con una canción de expresión corporal despertamos brazos, piernas y cabeza para comenzar «{t}».\n"
                "La docente presenta una bolsa mágica con implementos rítmicos y motores.\n"
                "Dialogamos: ¿Qué juegos o pasos podemos crear hoy con estos materiales?\n"
                f"¡Vamos a movernos, bailar y jugar todos juntos en «{t}»!"
            ),
            (
                f"INICIO: Nos reunimos en asamblea en el patio o sala despejada para dar inicio a «{t}».\n"
                "La docente toca la pandereta con distintos ritmos y muestra los elementos del taller.\n"
                "Pregunta: ¿Qué partes del cuerpo moveremos hoy? ¿Están listos para seguir el ritmo?\n"
                f"Hoy viviremos una aventura llena de movimiento y coordinación en «{t}»."
            ),
        ]
        desarrollos = [
            (
                f"DESARROLLO: Se entregan los materiales del taller (pañuelos, aros, cintas o instrumentos) a cada niño para que exploren libremente sus movimientos en «{t}».\n"
                "La docente observa y anima al grupo: ¿Hacia dónde puedes mover tu material? ¿Puedes hacerlo arriba, abajo, rápido o lento?\n"
                "Luego la docente guía la dinámica corporal y rítmica paso a paso:\n"
                "a) Exploración del Ritmo y Espacio: Nos desplazamos libremente por todo el salón siguiendo el pulso de la música sin chocarnos.\n"
                "b) Secuencia o Juego Guiado: Realizamos los pasos, saltos o giros coordinados de «{t}» en parejas y en ronda.\n"
                "c) Vuelta a la Calma y Representación: Nos recostamos o sentamos en círculo respirando suavemente como globos y dibujamos en una hoja lo que más disfrutamos.\n"
                "Se celebra lo logrado: ¡Miren qué bien coordinaron sus movimientos y qué bonito compartieron el espacio!\n"
                "En círculo realizamos una última demostración alegre aplaudiendo a cada grupo."
            ),
            (
                f"DESARROLLO: Los niños manipulan y prueban libremente los implementos preparados para «{t}» en un espacio amplio y seguro.\n"
                "La docente fomenta la expresión: ¿Qué movimiento nuevo inventaste? ¿Cómo acompañamos el ritmo con nuestras palmas?\n"
                "Desarrollamos la actividad central en tres momentos:\n"
                "a) Activación corporal: Movemos todo el cuerpo al compás de las claves o pistas musicales.\n"
                "b) Reto colectivo: Participamos en las estaciones o coreografía lúdica de «{t}» colaborando con nuestros compañeros.\n"
                "c) Relajación y dibujo: Escuchamos una melodía suave para descansar y plasmamos con crayolas nuestra experiencia.\n"
                "Destacamos la alegría, coordinación y respeto mostrados por todos.\n"
                "Compartimos nuestros dibujos en el mural del salón."
            ),
            (
                f"DESARROLLO: Repartimos los elementos expresivos del taller «{t}» invitando a los niños a crear movimientos espontáneos.\n"
                "La docente acompaña con entusiasmo: ¿Cómo nos movemos si la música sube o baja?\n"
                "Realizamos la secuencia motriz y expresiva:\n"
                "a) Juego individual: Cada niño explora alturas, velocidades y equilibrios con su material.\n"
                "b) Dinámica grupal: Formamos rondas, trenes o figuras colectivas desarrollando «{t}».\n"
                "c) Calma y verbalización: Respiramos profundo, relajamos el cuerpo y comentamos cómo nos sentimos.\n"
                "Felicitamos el entusiasmo y cuidado mutuo durante toda la sesión.\n"
                "Nos despedimos de la pista con un saludo artístico grupal."
            ),
            (
                f"DESARROLLO: Iniciamos la exploración activa con los materiales preparados para «{t}».\n"
                "La docente pregunta y guía: ¿De qué otra forma podemos pasar o bailar con nuestros amigos?\n"
                "Avanzamos por las fases del taller:\n"
                "a) Desplazamiento libre: Reconocemos el espacio total y parcial moviéndonos con seguridad.\n"
                "b) Acción principal: Ejecutamos con alegría los juegos o ritmos de «{t}».\n"
                "c) Relajación y registro gráfico: Descansamos sobre petates y dibujamos el momento más divertido.\n"
                "Revisamos juntos lo vivido valorando la participación de cada niño y niña.\n"
                "Guardamos los implementos en su lugar cantando en equipo."
            ),
        ]
        cierres = [
            f"CIERRE: ¿Qué movimiento o paso te gustó más en «{t}»? ¿Cómo se sintió tu cuerpo al jugar y al relajarte? ¿Fue fácil o difícil seguir el ritmo?",
            f"CIERRE: ¿Con qué materiales jugamos hoy en «{t}»? ¿Qué fue lo más divertido de movernos todos juntos? Nos damos un fuerte aplauso.",
            f"CIERRE: ¿Qué partes de nuestro cuerpo movimos en «{t}»? ¿Cómo cuidamos a nuestros compañeros? Ordenamos el espacio con alegría.",
            f"CIERRE: ¿Qué dibujaste sobre tu experiencia en «{t}»? ¿Te gustaría volver a realizar este juego? Felicitamos a todo el grupo.",
        ]

    # 5. Taller Gráfico-Plástico / Arte / Manualidades / General (cualquier otro título)
    else:
        inicios = [
            (
                f"INICIO: La docente canta una canción corta motivadora para despertar las manitos creativas y dar inicio al taller «{t}».\n"
                "La docente saca de una caja mágica decorada los materiales, muestras y siluetas grandes preparados para hoy.\n"
                f"Pregunta: ¿Conocen estos materiales? ¿Qué colores, formas y texturas tienen? ¿Qué creen que podemos crear o descubrir hoy en «{t}»?\n"
                f"Hoy vamos a participar en «{t}»: exploraremos los materiales, seguiremos los pasos creativos y compartiremos nuestras obras."
            ),
            (
                f"INICIO: En asamblea entonamos una rima alegre mientras la docente descubre una bandeja sorpresa con los insumos del taller «{t}».\n"
                "Mostramos una lámina o modelo inspirador y dejamos que los niños observen cada elemento.\n"
                f"Pregunta al grupo: ¿Para qué nos servirán estos materiales? ¿Cómo podemos combinarlos para realizar «{t}» cuidando nuestra aula?\n"
                "¡Hoy pondremos en práctica toda nuestra imaginación y talento trabajando en equipo!"
            ),
            (
                f"INICIO: Un títere artista llega al salón con una bolsa mágica llena de materiales coloridos para presentar el taller «{t}».\n"
                "Cantamos juntos una canción corta y observamos las piezas y herramientas que utilizaremos.\n"
                f"Pregunta: ¿Qué les gustaría elaborar hoy en «{t}»? ¿Qué acuerdos de orden y cuidado practicaremos?\n"
                "¡Manos listas para tocar, experimentar y crear con alegría!"
            ),
            (
                f"INICIO: Nos reunimos en semicírculo y abrimos el 'Cofre de la Creatividad' preparado especialmente para «{t}».\n"
                "La docente muestra los materiales principales e invita a describirlos.\n"
                "Dialogamos: ¿Qué colores y formas vemos aquí? ¿Alguna vez han realizado algo parecido?\n"
                f"Hoy disfrutaremos paso a paso de nuestro taller «{t}»."
            ),
        ]
        desarrollos = [
            (
                f"DESARROLLO: Se entregan los materiales del taller a cada niño o grupo pequeño para desarrollar «{t}». ¡Exploren libremente los materiales! Tóquenlos, observen sus formas, colores y texturas.\n"
                "La docente observa y fomenta la verbalización: ¿Qué material estás usando? ¿Cómo lo vas a combinar o colocar?\n"
                "La docente orienta la actividad práctica paso a paso:\n"
                f"a) Exploración y Selección: Cada niño elige y organiza en su mesa los elementos e insumos principales para «{t}».\n"
                f"b) Elaboración y Acción Creativa: Desarrollan paso a paso «{t}» experimentando, armando, pintando o clasificando con autonomía y apoyo afectuoso de la docente.\n"
                "c) Detalles y Socialización en el Entorno: Completan los detalles finales de su trabajo, lo relacionan con su entorno de aula y dejan ordenado su espacio.\n"
                "Se revisa lo que se logró: ¡Miren qué bien lo hicieron y qué creativos quedaron todos los trabajos de hoy!\n"
                f"Con las producciones terminadas, la docente y los niños arman una exposición o mural colectivo de «{t}» en la pizarra, nombrando lo que cada uno realizó."
            ),
            (
                f"DESARROLLO: Cada mesa recibe sus bandejas con insumos variados para experimentar libremente en «{t}».\n"
                "La docente acompaña con preguntas: ¿Qué colores o piezas elegiste? ¿Qué forma le estás dando a tu creación?\n"
                "Realizamos la secuencia guiada del taller:\n"
                f"a) Primer paso - Reconocimiento: Identificamos las características de cada material preparado para «{t}».\n"
                "b) Segundo paso - Manos a la obra: Aplicamos la técnica o dinámica del taller combinando formas, colores y texturas con creatividad.\n"
                "c) Tercer paso - Presentación grupal: Ubicamos nuestras creaciones en el panel del salón y compartimos cómo las hicimos.\n"
                "Celebramos juntos el esfuerzo y cuidado de los materiales en cada mesa.\n"
                "Recorremos nuestra pequeña galería felicitando el trabajo de todos nuestros amigos."
            ),
            (
                f"DESARROLLO: Se distribuyen los recursos en cada equipo invitando a manipularlos con curiosidad durante «{t}».\n"
                "La docente motiva la expresión oral: ¿Qué estás construyendo o decorando? ¿Por qué elegiste esos elementos?\n"
                "Avanzamos por las tres etapas de la actividad:\n"
                "a) Organización de materiales: Clasificamos y preparamos las piezas o pinturas que vamos a emplear.\n"
                f"b) Desarrollo creativo: Elaboramos con entusiasmo «{t}», ayudándonos solidariamente entre compañeros.\n"
                "c) Asociación y exhibición: Relacionamos lo creado con objetos o vivencias del aula y lo exponemos en la pizarra.\n"
                "Revisamos con alegría todo lo logrado por el grupo.\n"
                "Nos brindamos un aplauso por mantener el salón limpio y ordenado."
            ),
            (
                f"DESARROLLO: Los niños reciben sus materiales individuales y grupales para dar vida al taller «{t}».\n"
                "La docente observa y conversa: ¿Qué paso estás realizando ahora? ¿Cómo te está quedando?\n"
                "Desarrollamos la experiencia en tres momentos:\n"
                "a) Contacto inicial: Exploramos texturas, tamaños y posibilidades de los materiales entregados.\n"
                f"b) Creación paso a paso: Construimos, modelamos o pintamos nuestra propuesta de «{t}» al compás de música suave.\n"
                "c) Mural colectivo: Integramos todos los trabajos en un rincón especial del aula nombrando cada elemento utilizado.\n"
                "Verificamos juntos qué hermoso quedó nuestro mural del día.\n"
                "Guardamos los materiales restantes cantando la canción del orden."
            ),
        ]
        cierres = [
            f"CIERRE: ¿Qué fue lo que más te gustó de «{t}»? ¿Qué materiales utilizaste para tu creación? ¿Fue fácil o difícil realizarlo hoy?",
            f"CIERRE: ¿Cómo te sentiste participando en el taller «{t}»? ¿Qué construiste o creaste con tus amigos? ¿A quién se lo mostrarás?",
            f"CIERRE: ¿Qué pasos seguimos hoy en «{t}»? ¿Cuál fue tu parte favorita del taller? Ordenamos el aula y nos felicitamos.",
            f"CIERRE: ¿Qué aprendimos y creamos hoy en «{t}»? ¿Te gustó compartir los materiales con tu equipo? Nos damos un fuerte aplauso.",
        ]

    ini_txt = inicios[v]
    des_txt = desarrollos[v]
    cie_txt = cierres[v]
    bloque = f"Taller: {t}\n{ini_txt}\n{des_txt}\n{cie_txt}"
    return {
        "inicio": ini_txt,
        "desarrollo": des_txt,
        "cierre": cie_txt,
        "bloque": bloque,
    }


def _build_pregunta_retadora(titulo: str, comp_id: str, variant: int = 0) -> str:
    """Genera una pregunta retadora o problematización acorde a la competencia y edad (Tabla 0 del documento oficial)."""
    t = titulo.strip()
    v = abs(int(variant or 0)) % 4
    by_comp = {
        "mat_cantidad": [
            f"¿Cómo podemos agrupar, comparar y contar los elementos para resolver el reto de «{t}»?",
            f"¿Dónde habrá más, menos o la misma cantidad en «{t}»? ¿Cómo lo podemos comprobar?",
            f"¿De qué maneras diferentes podemos ordenar o repartir los materiales en «{t}»?",
            f"¿Cómo sabremos cuántos elementos necesitamos en «{t}» sin equivocarnos?",
        ],
        "mat_forma": [
            f"¿Qué formas, tamaños o recorridos esconden los objetos de «{t}» y cómo podemos descubrirlos?",
            f"¿Cómo podemos ubicarnos o construir usando las formas de «{t}»?",
            f"¿En qué se parecen y diferencian las formas que encontraremos hoy en «{t}»?",
            f"¿Cómo resolveremos el reto espacial y de formas en «{t}»?",
        ],
        "com_lee": [
            f"¿Qué pistas nos dan las imágenes y palabras para descubrir el mensaje de «{t}»?",
            f"¿Qué creen que sucederá en «{t}» y cómo podemos comprobar nuestras ideas al leer?",
            f"¿Quiénes serán los protagonistas y qué nos querrá enseñar «{t}»?",
            f"¿Cómo podremos entender y contar con nuestras propias palabras lo que dice «{t}»?",
        ],
        "com_escribe": [
            f"¿Qué necesitamos planificar y escribir para que todos comprendan nuestro mensaje en «{t}»?",
            f"¿Para quién escribiremos hoy en «{t}» y cómo expresaremos nuestras ideas?",
            f"¿Cómo podemos organizar nuestros trazos, dibujos y palabras para crear «{t}»?",
            f"¿Qué debería decir nuestro texto de «{t}» para que quede claro y bonito?",
        ],
        "com_arte": [
            f"¿Qué materiales, sonidos o movimientos podemos explorar para crear nuestra propia obra en «{t}»?",
            f"¿Cómo expresaremos nuestras ideas y emociones de forma creativa en «{t}»?",
            f"¿Qué pasaría si combinamos diferentes colores, texturas o ritmos en «{t}»?",
            f"¿Cómo podemos contar algo especial a través de nuestra creación artística en «{t}»?",
        ],
        "ps_identidad": [
            f"¿Cómo nos sentimos frente a lo que vivimos en «{t}» y qué nos hace únicos?",
            f"¿Qué podemos hacer para cuidarnos y expresar nuestras emociones con respeto en «{t}»?",
            f"¿Qué cualidades descubrimos en nosotros mismos al participar en «{t}»?",
            f"¿Cómo demostramos autonomía y valoración personal durante «{t}»?",
        ],
        "ps_convive": [
            f"¿Qué problema o situación debemos resolver juntos en «{t}» para convivir en armonía?",
            f"¿Qué acuerdos y decisiones nos ayudarán a compartir con respeto en «{t}»?",
            f"¿Cómo podemos cuidar a nuestros compañeros y a nuestro entorno durante «{t}»?",
            f"¿Qué pasaría si no escuchamos ni respetamos los turnos en «{t}»?",
        ],
        "ps_religion": [
            f"¿Qué enseñanza de amor y bondad nos invita a practicar hoy «{t}»?",
            f"¿Cómo podemos cuidar la creación y amar a nuestro prójimo a partir de «{t}»?",
            f"¿Qué nos dice el relato sobre ser buenas personas y compartir con alegría en «{t}»?",
            f"¿De qué manera podemos vivir los valores aprendidos hoy en «{t}» con nuestra familia y amigos?",
        ],
        "psico_motricidad": [
            f"¿De qué maneras seguras y creativas podemos mover nuestro cuerpo en «{t}»?",
            f"¿Cómo mantendremos el equilibrio, la coordinación y el cuidado de los amigos en «{t}»?",
            f"¿Qué partes de nuestro cuerpo usaremos para superar los retos motrices de «{t}»?",
            f"¿Cómo nos sentiremos al movernos libremente y luego volver a la calma en «{t}»?",
        ],
        "cyt_indaga": [
            f"¿Qué creen que ocurrirá en «{t}» y cómo podemos comprobarlo como pequeños investigadores?",
            f"¿Por qué sucede lo que observamos en «{t}» y qué necesitaremos para averiguarlo?",
            f"¿Cómo podemos registrar los cambios que descubramos durante «{t}»?",
            f"¿Qué pregunta curiosa nos gustaría responder hoy experimentando en «{t}»?",
        ],
    }
    defaults = [
        f"¿Qué queremos descubrir y compartir hoy en «{t}»?",
        f"¿Cómo podemos expresar nuestras ideas sobre «{t}» escuchando con respeto a los demás?",
        f"¿Qué pasaría si todos participamos con nuestras propuestas en «{t}»?",
        f"¿De qué manera nos organizaremos para dialogar y aprender juntos en «{t}»?",
    ]
    options = by_comp.get(comp_id, defaults)
    return options[v]


def _build_procesos_didacticos_desarrollo(titulo: str, comp_id: str, variant: int = 0) -> str:
    """
    Construye el bloque DESARROLLO siguiendo ESTRICTAMENTE los pasos y nombres oficiales
    del documento 'Procesos_didacticos_Inicial_5_anos_2027.docx' según la competencia.
    """
    t = titulo.strip()
    v = abs(int(variant or 0)) % 4

    def _fmt(steps: List[tuple]) -> str:
        return "\n".join(f"{name}: {desc}" for name, desc in steps)

    if comp_id == "ps_identidad":
        sets = [
            [
                ("Vivencia de experiencias", f"Los niños participan en un juego simbólico o dinámica corporal cercana a «{t}»."),
                ("Reconocimiento de sí mismos", f"Identifican sus gustos, características personales y posibilidades al desarrollar «{t}»."),
                ("Expresión de emociones", "Comparten con palabras, gestos o tarjetas de caritas cómo se sienten durante la experiencia."),
                ("Valoración personal", "La docente refuerza con afecto sus logros y cualidades únicas, promoviendo la autoconfianza."),
                ("Reflexión", f"En ronda conversan sobre lo vivido en «{t}» y cómo cuidarse y quererse a sí mismos."),
            ],
            [
                ("Vivencia de experiencias", f"Exploramos situaciones cotidianas con títeres y espejos vinculadas a «{t}»."),
                ("Reconocimiento de sí mismos", "Se observan y nombran lo que más les gusta de sí mismos y de sus compañeros."),
                ("Expresión de emociones", "Representan con gestos y voz distintas emociones que surgen en «{t}»."),
                ("Valoración personal", "Reciben palabras positivas del grupo valorando su esfuerzo y autonomía."),
                ("Reflexión", f"Dialogan sobre qué aprendieron de sí mismos al participar en «{t}»."),
            ],
            [
                ("Vivencia de experiencias", f"Vivencian dinámicas sensoriales y de movimiento inspiradas en «{t}»."),
                ("Reconocimiento de sí mismos", "Reconocen lo que pueden hacer por sí solos y aquello en lo que desean mejorar."),
                ("Expresión de emociones", "Expresan sus sentimientos mediante el dibujo y el diálogo respetuoso."),
                ("Valoración personal", "Celebran en grupo la identidad y los talentos de cada niño y niña."),
                ("Reflexión", f"Comentan qué les gustó más de conocerse mejor durante «{t}»."),
            ],
            [
                ("Vivencia de experiencias", f"Dramatizan escenas breves de la vida diaria relacionadas con «{t}»."),
                ("Reconocimiento de sí mismos", "Mencionan sus preferencias, hábitos y cualidades frente al grupo."),
                ("Expresión de emociones", "Señalan con apoyos visuales qué emoción sienten y cómo regularla."),
                ("Valoración personal", "Arman un mural donde cada niño destaca una cualidad especial suya."),
                ("Reflexión", f"Reflexionan brevemente sobre la importancia de respetarse y valorarse en «{t}»."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "ps_convive":
        sets = [
            [
                ("Problematización", f"Se presenta una situación cotidiana o lámina sobre «{t}» que plantea un reto de convivencia."),
                ("Análisis de situaciones", "Los niños observan y comentan qué está ocurriendo y cómo se sienten los involucrados."),
                ("Diálogo y reflexión", "En asamblea escuchan distintas opiniones, reconociendo la importancia del respeto y los acuerdos."),
                ("Toma de decisiones", f"Acuerdan normas o soluciones concretas para convivir mejor en «{t}»."),
                ("Participación", "Ponen en práctica los acuerdos en una actividad grupal colaborativa y dibujan su compromiso."),
            ],
            [
                ("Problematización", f"Mediante un títere se dramatiza un conflicto sencillo relacionado con «{t}»."),
                ("Análisis de situaciones", "Identifican por qué ocurrió el problema y qué acciones ayudan o lastiman."),
                ("Diálogo y reflexión", "Conversan en círculo expresando ideas con respeto y esperando su turno."),
                ("Toma de decisiones", "Eligen democráticamente los acuerdos que pondrán en práctica en el aula."),
                ("Participación", f"Ejecutan un juego cooperativo aplicando las decisiones tomadas en «{t}»."),
            ],
            [
                ("Problematización", f"Observan un caso ilustrado sobre el cuidado del aula y los amigos vinculado a «{t}»."),
                ("Análisis de situaciones", "Comparan conductas positivas y negativas expresando sus razones con sencillez."),
                ("Diálogo y reflexión", "Reflexionan sobre cómo sentirse bien todos cuando compartimos y nos cuidamos."),
                ("Toma de decisiones", "Definen compromisos grupales que la docente registra en un papelote."),
                ("Participación", "Asumen pequeños roles de colaboración y estampan su firma o huella en los acuerdos."),
            ],
            [
                ("Problematización", f"Se plantea un dilema breve con juguetes o materiales del salón relacionado con «{t}»."),
                ("Análisis de situaciones", "Analizan juntos las consecuencias de no respetar turnos o normas."),
                ("Diálogo y reflexión", "Dialogan proponiendo formas amables de resolver la situación."),
                ("Toma de decisiones", "Seleccionan la mejor solución acordada por todos."),
                ("Participación", f"Comparten materiales en equipo demostrando lo acordado durante «{t}»."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "ps_religion":
        sets = [
            [
                ("Observación de situaciones", f"Observan láminas o escenas cotidianas relacionadas con «{t}» y comentan lo que ven."),
                ("Escucha y comprensión de relatos bíblicos", f"Escuchan un relato bíblico adaptado a la edad vinculado a «{t}» y responden preguntas sencillas."),
                ("Reflexión", "Dialogan sobre el mensaje de amor, respeto y cuidado de la creación que deja el relato."),
                ("Expresión", "Expresan lo comprendido mediante un dibujo, canto, oración breve o dramatización."),
                ("Vivencia de valores", "Asumen un gesto concreto de cariño, ayuda o gratitud para practicarlo en el aula y en casa."),
            ],
            [
                ("Observación de situaciones", f"Exploran objetos o imágenes de la vida diaria que nos acercan al tema «{t}»."),
                ("Escucha y comprensión de relatos bíblicos", f"Con apoyo de imágenes grandes escuchan atentamente la narración bíblica de «{t}»."),
                ("Reflexión", "Conversan en asamblea sobre cómo nos enseña a ser buenos amigos y agradecer."),
                ("Expresión", "Plasman en una hoja o mural el momento del relato que más les conmovió."),
                ("Vivencia de valores", "Proponen una acción amable para compartir con su familia o compañeros hoy."),
            ],
            [
                ("Observación de situaciones", f"Analizan una breve escena con títeres sobre ayudar y compartir en «{t}»."),
                ("Escucha y comprensión de relatos bíblicos", f"Escuchan y comentan un relato breve sobre el amor de Dios relacionado con «{t}»."),
                ("Reflexión", "Reconocen la importancia de agradecer, perdonar y cuidar a los demás."),
                ("Expresión", "Cantan una canción alegre y decoran una tarjeta o dibujo simbólico."),
                ("Vivencia de valores", "Se comprometen a practicar el valor trabajado durante el juego y las rutinas."),
            ],
            [
                ("Observación de situaciones", f"Identifican gestos de bondad y cuidado en fotografías presentadas para «{t}»."),
                ("Escucha y comprensión de relatos bíblicos", f"Participan en la lectura ilustrada del relato bíblico asociado a «{t}»."),
                ("Reflexión", "Dialogan con sencillez sobre qué nos invita a mejorar esta enseñanza."),
                ("Expresión", "Realizan una oración de agradecimiento y representan el mensaje con plastilina o crayolas."),
                ("Vivencia de valores", "Llevan un pequeño compromiso de amor y respeto para vivir en casa."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "psico_motricidad":
        sets = [
            [
                ("Asamblea", f"En ronda acordamos las normas de cuidado y uso de los materiales para «{t}»."),
                ("Expresividad motriz", "Los niños exploran libremente el espacio y los materiales con movimientos espontáneos."),
                ("Desarrollo de la actividad motriz", f"Realizan el circuito o juego motor de «{t}» con desplazamientos, equilibrio, saltos y coordinación."),
                ("Relajación", "Vuelven a la calma respirando suave y escuchando música tranquila sobre colchonetas."),
                ("Expresión gráfico-plástica", "Representan con dibujo o plastilina lo que más disfrutaron mover y jugar."),
                ("Cierre", "Comparten brevemente su experiencia y su producción con el grupo."),
            ],
            [
                ("Asamblea", f"Dialogamos en el patio sobre el juego de «{t}» y cómo cuidaremos nuestro cuerpo y al compañero."),
                ("Expresividad motriz", "Experimentan distintas formas de moverse libremente al ritmo de la pandereta."),
                ("Desarrollo de la actividad motriz", f"Participan en estaciones motrices de coordinación y equilibrio propias de «{t}»."),
                ("Relajación", "Realizan estiramientos suaves y ejercicios de respiración profunda."),
                ("Expresión gráfico-plástica", "Dibujan en su hoja el recorrido o movimiento corporal que más les gustó."),
                ("Cierre", "Conversan en círculo sobre cómo se sintió su cuerpo antes y después de jugar."),
            ],
            [
                ("Asamblea", f"Recordamos acuerdos de seguridad y exploramos visualmente los recursos para «{t}»."),
                ("Expresividad motriz", "Se desplazan libremente con aros, cintas o telas según su iniciativa."),
                ("Desarrollo de la actividad motriz", f"Superan retos corporales de saltos, giros y lanzamientos en «{t}»."),
                ("Relajación", "Descansan con los ojos cerrados escuchando sonidos suaves de la naturaleza."),
                ("Expresión gráfico-plástica", "Modelan o pintan su momento favorito de la sesión motriz."),
                ("Cierre", "Exponen sus dibujos y verbalizan sus logros motores."),
            ],
            [
                ("Asamblea", f"Nos reunimos para presentar los materiales y reglas de cuidado en «{t}»."),
                ("Expresividad motriz", "Juegan corporalmente de manera libre expresando energía y creatividad."),
                ("Desarrollo de la actividad motriz", f"Ejecutan dinámicas motrices cooperativas enfocadas en «{t}»."),
                ("Relajación", "Regulan su respiración imaginando inflar y desinflar un globo."),
                ("Expresión gráfico-plástica", "Plasman gráficamente lo vivido durante el circuito en el aula."),
                ("Cierre", "Valoran su participación y la de sus compañeros con un aplauso."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "com_lee":
        sets = [
            [
                ("Antes de la lectura", f"Observan la portada e imágenes de «{t}» y formulan predicciones sobre de qué tratará."),
                ("Durante la lectura", "Escuchan y siguen la lectura expresiva con pausas para comentar escenas e hipótesis."),
                ("Después de la lectura", "Responden preguntas de comprensión, ordenan la secuencia y dibujan lo más importante."),
            ],
            [
                ("Antes de la lectura", f"Identifican pistas visuales, títulos y personajes de «{t}» anticipando su contenido."),
                ("Durante la lectura", "Participan en la lectura compartida señalando imágenes y gestos clave."),
                ("Después de la lectura", "Reconstruyen la historia con sus propias palabras y expresan qué mensaje les dejó."),
            ],
            [
                ("Antes de la lectura", f"Activan sus experiencias previas observando ilustraciones grandes de «{t}»."),
                ("Durante la lectura", "Acompañan el relato con entonación y verifican si sus predicciones se cumplieron."),
                ("Después de la lectura", "Elaboran un dibujo o secuencia gráfica del texto leído y la comparten."),
            ],
            [
                ("Antes de la lectura", f"Exploran siluetas y tarjetas de «{t}» conversando sobre lo que creen que ocurrirá."),
                ("Durante la lectura", "Leen junto a la docente el texto iconoverbal haciendo preguntas sencillas."),
                ("Después de la lectura", "Opinan sobre los personajes y representan la escena favorita en papel."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "com_escribe":
        sets = [
            [
                ("Planificación", f"Acuerdan qué van a escribir en «{t}», para quién está dirigido y qué desean comunicar."),
                ("Textualización", "Dictan sus ideas a la docente y escriben según su nivel de escritura usando trazos, grafismos, letras móviles y dibujos."),
                ("Revisión", "Leen juntos el texto producido, verifican si se entiende su mensaje, lo mejoran y lo comparten."),
            ],
            [
                ("Planificación", f"Organizan en un cuadro sencillo el propósito y destinatario del texto de «{t}»."),
                ("Textualización", "Producen su texto con acompañamiento docente, respetando su escritura espontánea y creatividad."),
                ("Revisión", "Escuchan la lectura de lo escrito, agregan detalles si es necesario y firman con su nombre."),
            ],
            [
                ("Planificación", f"Dialogan sobre los elementos e ideas que incluirá «{t}» antes de empezar."),
                ("Textualización", "Elaboran el mensaje mediante dictado colectivo y producción individual con apoyo visual."),
                ("Revisión", "Revisan en grupo sus producciones, decoran la versión final y la colocan en el mural."),
            ],
            [
                ("Planificación", f"Definen el tema, mensaje y forma de presentación para «{t}»."),
                ("Textualización", "Escriben a su manera acompañando sus ideas con dibujos expresivos."),
                ("Revisión", "Comparten lo que escribieron para comprobar si comunica lo que deseaban decir."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "com_arte":
        sets = [
            [
                ("Exploración y experimentación", f"Exploran libremente los materiales, colores, sonidos o movimientos propuestos para «{t}»."),
                ("Desarrollo de la propuesta creativa", f"Crean su producción artística individual o grupal inspirada en «{t}»."),
                ("Socialización", "Muestran sus creaciones en el mural o ronda, comentando qué hicieron."),
                ("Reflexión", "Dialogan sobre cómo se sintieron al crear y qué materiales les gustó más usar."),
            ],
            [
                ("Exploración y experimentación", f"Prueban texturas, herramientas y combinaciones sensoriales vinculadas a «{t}»."),
                ("Desarrollo de la propuesta creativa", "Dan forma a su idea artística con autonomía y acompañamiento respetuoso."),
                ("Socialización", "Presentan su obra a sus compañeros explicando sus colores o sonidos."),
                ("Reflexión", "Expresan qué disfrutaron del proceso creativo y aprecian el trabajo de los demás."),
            ],
            [
                ("Exploración y experimentación", f"Descubren ritmos, trazos o elementos plásticos relacionados con «{t}»."),
                ("Desarrollo de la propuesta creativa", "Ejecutan su proyecto artístico combinando técnicas de su elección."),
                ("Socialización", "Organizan una pequeña galería del aula para compartir sus producciones."),
                ("Reflexión", "Comentan qué descubrieron al experimentar y qué les gustaría volver a intentar."),
            ],
            [
                ("Exploración y experimentación", f"Manipulan libremente recursos expresivos del arte para inspirarse en «{t}»."),
                ("Desarrollo de la propuesta creativa", "Construyen su creación personal expresando emociones e imaginación."),
                ("Socialización", "Comparten con entusiasmo su obra frente al grupo."),
                ("Reflexión", "Valoramos juntos la diversidad y belleza de cada creación."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id in ("mat_cantidad", "mat_forma"):
        sets = [
            [
                ("Familiarización con el problema", f"Comprenden mediante juego y material concreto en qué consiste el reto de «{t}»."),
                ("Búsqueda y ejecución de estrategias", "Exploran, agrupan, comparan o construyen usando material concreto y su cuerpo para resolverlo."),
                ("Socialización de representaciones", "Muestran y explican con sus propias palabras cómo resolvieron el reto usando objetos o dibujos."),
                ("Reflexión y formalización", "Junto con la docente consolidan la noción matemática aprendida de forma sencilla."),
                ("Planteamiento de otros problemas", "Aplican lo descubierto a una nueva situación cotidiana del aula."),
            ],
            [
                ("Familiarización con el problema", f"Escuchan y observan la situación problemática lúdica sobre «{t}», identificando qué se busca resolver."),
                ("Búsqueda y ejecución de estrategias", "Prueban diversas ideas manipulando bloques, tapitas o figuras en equipo."),
                ("Socialización de representaciones", "Comparten sus estrategias y representaciones gráficas frente a sus compañeros."),
                ("Reflexión y formalización", "Revisan juntos qué funcionó y verbalizan los conceptos matemáticos trabajados."),
                ("Planteamiento de otros problemas", "Resuelven un reto corto adicional con otros objetos del salón."),
            ],
            [
                ("Familiarización con el problema", f"Dialogan sobre el desafío matemático de «{t}» asegurando que todos comprendan la consigna."),
                ("Búsqueda y ejecución de estrategias", "Vivencian el reto con el cuerpo y luego con material concreto estructurado y no estructurado."),
                ("Socialización de representaciones", "Explican oralmente sus procedimientos y muestran sus registros en papel."),
                ("Reflexión y formalización", "Formalizan la idea matemática principal a partir de sus propios hallazgos."),
                ("Planteamiento de otros problemas", "Proponen o resuelven una variante divertida usando lo aprendido."),
            ],
            [
                ("Familiarización con el problema", f"Observan los materiales y comentan con la docente el problema planteado en «{t}»."),
                ("Búsqueda y ejecución de estrategias", "Aplican estrategias propias de conteo, clasificación o ubicación espacial."),
                ("Socialización de representaciones", "Exponen sus trabajos concretos y gráficos comparando distintas soluciones."),
                ("Reflexión y formalización", "Consolidan el aprendizaje nombrando con claridad las relaciones descubiertas."),
                ("Planteamiento de otros problemas", "Llevan la noción aprendida a un juego rápido en los sectores del aula."),
            ],
        ]
        return _fmt(sets[v])

    if comp_id == "cyt_indaga":
        sets = [
            [
                ("Problematización", f"Plantean una pregunta curiosa e investigable a partir de la observación de «{t}»."),
                ("Planteamiento de hipótesis", "Expresan sus predicciones e ideas iniciales sobre qué ocurrirá y la docente las anota."),
                ("Elaboración del plan de acción", "Acuerdan qué materiales e instrumentos sencillos usarán para investigar."),
                ("Recojo y registro de datos", "Exploran, experimentan con lupas o recipientes y registran con dibujos lo observado."),
                ("Análisis de resultados", "Comparan lo que descubrieron con sus hipótesis iniciales."),
                ("Estructuración del saber construido", "Construyen juntos una conclusión sencilla sobre lo indagado."),
                ("Evaluación y comunicación", f"Comparten sus hallazgos y dibujos de «{t}» explicando qué aprendieron."),
            ],
            [
                ("Problematización", f"Observan muestras reales relacionadas con «{t}» y formulan una pregunta problema."),
                ("Planteamiento de hipótesis", "Proponen posibles respuestas basadas en sus saberes previos."),
                ("Elaboración del plan de acción", "Organizan los pasos y materiales seguros para realizar la exploración."),
                ("Recojo y registro de datos", "Realizan la experiencia guiada anotando o dibujando sus observaciones."),
                ("Análisis de resultados", "Revisan juntos los resultados para comprobar si coinciden con sus ideas previas."),
                ("Estructuración del saber construido", "Verbalizan con apoyo docente la explicación del fenómeno observado."),
                ("Evaluación y comunicación", "Exponen sus fichas de investigación a sus compañeros."),
            ],
            [
                ("Problematización", f"Descubren una situación intrigante en «{t}» que despierta su curiosidad científica."),
                ("Planteamiento de hipótesis", "Dictan sus predicciones en un papelote de hipótesis."),
                ("Elaboración del plan de acción", "Seleccionan instrumentos de observación y normas de cuidado."),
                ("Recojo y registro de datos", "Manipulan y observan atentamente, plasmando cambios mediante dibujos."),
                ("Análisis de resultados", "Contrastan sus registros gráficos con lo que pensaban al inicio."),
                ("Estructuración del saber construido", "Elaboran una idea final clara acorde a su edad."),
                ("Evaluación y comunicación", "Presentan sus conclusiones en una breve rueda científica."),
            ],
            [
                ("Problematización", f"Surgen preguntas a partir de un elemento natural o fenómeno de «{t}»."),
                ("Planteamiento de hipótesis", "Comparten lo que creen que sucederá antes de experimentar."),
                ("Elaboración del plan de acción", "Planifican cómo comprobar sus ideas paso a paso en equipo."),
                ("Recojo y registro de datos", "Ejecutan la indagación y registran lo que ven con marcas o dibujos."),
                ("Análisis de resultados", "Conversan sobre los datos obtenidos y resuelven dudas."),
                ("Estructuración del saber construido", "Sintetizan el nuevo conocimiento en el mural del aula."),
                ("Evaluación y comunicación", "Comunican lo que descubrieron y cómo cuidaron los materiales."),
            ],
        ]
        return _fmt(sets[v])

    # com_oral (por defecto)
    sets = [
        [
            ("Antes del discurso", f"Se ubican en asamblea, acuerdan normas de escucha y se preparan para conversar sobre «{t}»."),
            ("Durante el discurso", f"Expresan sus ideas, vivencias y respuestas sobre «{t}» usando gestos y vocabulario cotidiano, escuchando a sus compañeros."),
            ("Después del discurso", "Dialogan sobre lo escuchado, rescatan las ideas principales y representan lo conversado con un dibujo."),
        ],
        [
            ("Antes del discurso", f"Observan láminas o el material disparador de «{t}» y recuerdan esperar su turno para hablar."),
            ("Durante el discurso", "Participan activamente en diálogos, rimas o juegos verbales manteniendo el tema."),
            ("Después del discurso", "Comentan qué idea les gustó más y comparten su registro gráfico en grupo."),
        ],
        [
            ("Antes del discurso", f"Activan sus saberes y preparan su voz e ideas para compartir en «{t}»."),
            ("Durante el discurso", "Narran o responden preguntas sobre «{t}» en un clima de respeto y confianza."),
            ("Después del discurso", "Sintetizan juntos los aportes en un papelote y valoran lo aprendido."),
        ],
        [
            ("Antes del discurso", f"Acuerdan el propósito de la conversación y observan pistas visuales de «{t}»."),
            ("Durante el discurso", "Intervienen con claridad y entusiasmo apoyándose en recursos no verbales."),
            ("Después del discurso", "Recuerdan lo más importante del intercambio oral y lo plasman creativamente."),
        ],
    ]
    return _fmt(sets[v])


def _validate_uses_procesos_didacticos(act_text: str, chosen_comp: Dict[str, Any]) -> bool:
    """Verifica que el texto generado por IA incluya >= 75% de los pasos oficiales en nombre literal."""
    if not act_text or not act_text.strip():
        return False
    procesos = chosen_comp.get("procesos_didacticos") or []
    if not procesos:
        return True
    act_low = act_text.lower()
    hits = 0
    for p in procesos:
        paso = (p.get("paso") or "").strip().lower()
        if paso and paso in act_low:
            hits += 1
    return (hits / len(procesos)) >= 0.75


def _contextual_moments_for_title(
    titulo: str,
    nombre_proyecto: str,
    comp_id: str,
    variant: int = 0,
) -> Dict[str, str]:
    """
    Genera Motivación, Saberes previos, Desarrollo (1, 2, 3) y Cierre cortos, específicos
    y 100% coherentes con el tema real del título de la sesión (evitando plantillas genéricas).
    """
    t = titulo.strip()
    tl = t.lower()
    proy = (nombre_proyecto or "nuestro proyecto").strip()
    v = abs(int(variant or 0)) % 4

    # 1. Planificación / inicio del proyecto
    if any(k in tl for k in ("iniciamos", "planificamos", "proyecto", "aventura", "elegimos", "negociacion", "negociación")):
        mots = [
            f"La docente presenta un 'Cofre de Ideas' con láminas y un cartel en blanco de «{proy}», cantando una canción corta para despertar el interés sobre «{t}».",
            f"El títere 'Curiosín' llega con una pizarra mágica y fotografías de actividades divertidas para conversar sobre lo que haremos en «{t}».",
            f"Desplegamos un papelote colorido con signos de interrogación y pistas visuales que invitan a los niños a proponer ideas en «{t}».",
            f"Entonamos una rima de bienvenida con pandereta y abrimos un sobre gigante con imágenes disparadoras sobre «{t}».",
        ]
        sabs = [
            f"En asamblea preguntamos: ¿De qué tratará nuestro proyecto «{proy}»? ¿Qué actividades les gustaría realizar en «{t}»?",
            f"Conversamos en semicírculo: ¿Qué sabemos sobre «{t}»? ¿Cómo nos organizaremos para aprender y jugar todos juntos?",
            f"Con la dinámica de la pelota preguntona dialogamos: ¿Qué queremos descubrir esta semana en «{t}»?",
            f"Observando las láminas preguntamos: ¿Por qué será divertido «{t}»? ¿Qué materiales del aula necesitaremos?",
        ]
        acts = [
            f"1) Asamblea de planificación: Dialogamos sobre nuestras propuestas para «{t}» escuchando a cada compañero. 2) Cuadro planificador: Los niños dictan a la docente qué haremos, cómo lo haremos y qué necesitaremos en un papelote. 3) Dibujo de compromiso: Cada niño dibuja la actividad que más le ilusiona realizar y la pega en el mural.",
            f"1) Lluvia de ideas: Expresamos libremente nuestras opiniones y curiosidades sobre «{t}». 2) Elección democrática: Votamos con caritas felices o stickers para organizar las actividades del proyecto «{proy}». 3) Cartel grupal: Decoramos con nuestras huellas y dibujos el cartel inaugurador del proyecto.",
            f"1) Diálogo con tarjetas: Exploramos imágenes de juegos, cuentos y experimentos vinculados a «{t}». 2) Registro colectivo: Construimos juntos nuestro organizador visual anotando los aportes de los niños. 3) Socialización: Leemos en voz alta lo planificado y dibujamos nuestra idea favorita.",
            f"1) Rueda de propuestas: Usamos el micrófono mágico para que cada niño proponga una actividad en «{t}». 2) Mapa del proyecto: Armamos en la pizarra la ruta de aprendizaje con dibujos y palabras clave. 3) Expresión gráfica: Pintamos un banderín personal para decorar el mural de «{proy}».",
        ]
        cies = [
            f"En asamblea revisamos nuestro cuadro planificador: ¿Qué acordamos hoy en «{t}»? ¿Cómo nos sentimos al proponer nuestras ideas? Nos felicitamos con un fuerte aplauso.",
            f"Frente al mural comentamos: ¿Qué actividad de «{t}» les entusiasma más? ¿Escuchamos con respeto a nuestros amigos? Celebramos el inicio del proyecto.",
            f"Con el dado preguntón reflexionamos: ¿Qué planificamos hoy?, ¿Cómo participamos todos juntos? La docente valora cada aporte con afecto.",
            f"Observamos nuestros dibujos y dialogamos: ¿Para qué nos servirá lo que organizamos hoy en «{t}»? Nos despedimos cantando con alegría.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 2. Cuentos / lectura / afiches / historias
    if any(k in tl for k in ("cuento", "historia", "leemos", "lectura", "afiche", "cartel", "fabula", "fábula", "relato", "imagenes", "imágenes")):
        mots = [
            f"La docente muestra un sobre misterioso que cubre la portada ilustrada de «{t}», acompañando con sonido de campanitas para despertar la curiosidad.",
            f"Abrimos el teatrino Kamishibai del aula con una cortina mágica para descubrir a los personajes de «{t}».",
            f"Un títere lector llega con una lupa gigante invitando a los niños a buscar pistas en las ilustraciones de «{t}».",
            f"Nos sentamos en la alfombra de lectura y descubrimos una caja literaria con siluetas de los personajes de «{t}».",
        ]
        sabs = [
            f"Observando las imágenes preguntamos: ¿Quiénes aparecen aquí? ¿De qué creen que tratará «{t}»?",
            f"Dialogamos antes de leer: ¿Qué observan en la portada de «{t}»? ¿Qué creen que pasará con los personajes?",
            f"Preguntamos al grupo: ¿Alguna vez han visto o escuchado algo parecido a «{t}»? Anotamos sus hipótesis en la pizarra.",
            f"Conversamos con curiosidad: ¿Qué mensaje nos traerá hoy «{t}»? ¿Cómo creen que terminará la historia?",
        ]
        acts = [
            f"1) Antes de la lectura: Observamos las ilustraciones de «{t}» y formulamos predicciones sobre el contenido. 2) Durante la lectura: Escuchamos el relato con entonación expresiva, haciendo pausas breves para comentar qué sucede en cada escena. 3) Después de la lectura: Ordenamos tarjetas secuenciales de la historia y dibujamos la parte que más nos gustó.",
            f"1) Exploración del texto: Identificamos imágenes y palabras clave en «{t}». 2) Lectura compartida: Seguimos la lectura con apoyo de láminas grandes, comprobando si nuestras hipótesis se cumplieron. 3) Expresión gráfica: Modelamos o dibujamos a nuestro personaje favorito y explicamos su enseñanza.",
            f"1) Anticipación: Describimos los detalles visuales de «{t}» en semicírculo. 2) Lectura interactiva: Participamos imitando gestos y sonidos de la historia mientras la docente guía la lectura. 3) Comprensión: Respondemos preguntas sobre lo leído y plasmamos el mensaje principal en una hoja.",
            f"1) Pistas visuales: Descubrimos los personajes y escenarios de «{t}». 2) Momento lector: Leemos juntos el texto iconoverbal señalando cada imagen con entusiasmo. 3) Reconstrucción: Con nuestras propias palabras narramos lo ocurrido y coloreamos la escena final.",
        ]
        cies = [
            f"En asamblea reflexionamos: ¿De qué trató «{t}»? ¿Qué enseñanza nos dejó hoy y cuál fue su parte favorita?",
            f"Compartimos nuestros dibujos de la lectura y dialogamos: ¿Qué aprendimos con «{t}»? ¿Cómo nos sentimos al escuchar el relato?",
            f"Con tarjetas de los personajes comentamos: ¿Qué fue lo que más nos gustó de «{t}»? Felicitamos la escucha atenta de todos.",
            f"En ronda literaria respondemos: ¿Se cumplieron nuestras ideas iniciales sobre «{t}»? ¿A quién le contaremos esta historia en casa?",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 3. Creación de textos / escritura / vocales / nombres / tarjetas
    if any(k in tl for k in ("escribimos", "creamos un cuento", "tarjeta", "carta", "invitacion", "invitación", "vocal", "nombre", "nota", "mensaje")):
        mots = [
            f"La docente presenta un 'Buzón Mágico' con sobres de colores, letras grandes y plumones brillantes para elaborar juntos «{t}».",
            f"Sacamos el 'Dado Cuentacuentos' con figuras de personajes y lugares para inspirar nuestra creación en «{t}».",
            f"Un títere cartero visita el salón pidiendo ayuda a los niños para escribir y decorar «{t}».",
            f"Mostramos una maleta con letras móviles, carteles y plantillas decoradas para trabajar «{t}».",
        ]
        sabs = [
            f"Preguntamos en asamblea: ¿Para quién elaboraremos «{t}»? ¿Qué mensaje o historia queremos comunicar?",
            f"Conversamos: ¿Cómo podemos escribir o dibujar nuestras ideas en «{t}»? ¿Qué letras o trazos conocemos?",
            f"Dialogamos en grupo: ¿Qué necesitamos decir en «{t}» para que todos nos entiendan?",
            f"Observando los ejemplos preguntamos: ¿Alguna vez han hecho algo como «{t}»? ¿Cómo empezaremos hoy?",
        ]
        acts = [
            f"1) Planificación: Acordamos en un cuadro sencillo qué vamos a escribir en «{t}», para quién y con qué propósito. 2) Textualización: Los niños dictan sus ideas a la docente y escriben a su manera con trazos, grafismos o letras acompañados de dibujos. 3) Revisión y publicación: Leemos juntos nuestra producción, la decoramos y la exhibimos en el mural.",
            f"1) Lluvia de ideas: Elegimos el mensaje o personajes principales para «{t}». 2) Escritura espontánea: Cada niño diseña su hoja usando grafismos propios, letras móviles y colores, firmando con su nombre. 3) Socialización: Compartimos con nuestros amigos lo que escribimos en nuestra creación.",
            f"1) Organización del texto: Dialogamos sobre las partes que tendrá «{t}». 2) Producción creativa: Elaboramos el texto en papelote mediante dictado a la docente y plasmamos nuestros trazos y dibujos individuales. 3) Presentación: Colocamos nuestros trabajos terminados en la pizarra para leerlos en grupo.",
            f"1) Exploración sensorial: Practicamos trazos y letras clave en el aire y en bandejas para «{t}». 2) Elaboración: Escribimos a nuestra manera y decoramos con creatividad nuestro trabajo de «{t}». 3) Lectura grupal: Mostramos con orgullo el mensaje creado a toda la clase.",
        ]
        cies = [
            f"Observamos nuestras producciones y reflexionamos: ¿Qué escribimos hoy en «{t}»? ¿Para quién lo hicimos y cómo nos quedó?",
            f"En asamblea comentamos: ¿Cómo logramos crear «{t}»? ¿Qué fue lo que más nos gustó dibujar o escribir hoy?",
            f"Leemos juntos el mural final y preguntamos: ¿Qué aprendimos al elaborar «{t}»? Celebramos el esfuerzo de cada pequeño autor.",
            f"En semicírculo compartimos: ¿Cómo nos sentimos al expresar nuestras ideas por escrito en «{t}»? Nos damos un aplauso cariñoso.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 4. Juegos verbales / palmadas / sílabas / rimas / adivinanzas
    if any(k in tl for k in ("palmada", "silaba", "sílaba", "sonido", "rima", "adivinanza", "trabalengua", "cancion", "canción", "palabra")):
        mots = [
            f"La docente saca de una caja musical tarjetas ilustradas y una pandereta para jugar con el ritmo de las palabras en «{t}».",
            f"Presentamos una ruleta colorida de imágenes y un micrófono de juguete para divertirnos con «{t}».",
            f"Un títere cantor nos enseña un juego de palmas y voces con objetos reales del salón para iniciar «{t}».",
            f"Mostramos un televisor de cartón con láminas grandes que van pasando al compás de palmadas para «{t}».",
        ]
        sabs = [
            f"Preguntamos: ¿Qué figuras vemos en las tarjetas? ¿Cómo suenan estas palabras si las decimos con palmadas en «{t}»?",
            f"Dialogamos en ronda: ¿Qué palabras conocemos sobre este tema? ¿Cuáles suenan cortas o largas en «{t}»?",
            f"Conversamos: ¿Cómo podemos jugar con nuestra voz y nuestras palmas hoy en «{t}»?",
            f"Escuchando un ejemplo preguntamos: ¿Cuántos golpes de voz tiene esta palabra? ¿Se animan a descubrirlo en «{t}»?",
        ]
        acts = [
            f"1) Juego rítmico grupal: Observamos tarjetas ilustradas y pronunciamos sus nombres acompañando con palmadas y zapateos en «{t}». 2) Dinámica por equipos: Clasificamos imágenes en la pizarra según sus sonidos o cantidad de palmadas usando tapitas o círculos. 3) Registro gráfico: Dibujamos las figuras trabajadas y pintamos un círculo por cada palmada realizada.",
            f"1) Calentamiento vocal: Jugamos con ecos, ritmos y gestos divertidos preparándonos para «{t}». 2) Exploración con imágenes: Cada niño saca una tarjeta de la bolsa mágica y juega con el grupo a expresar su sonido o rima en «{t}». 3) Ficha creativa: Coloreamos y decoramos las palabras descubiertas hoy.",
            f"1) Ronda de palabras: En semicírculo giramos la ruleta y descubrimos las imágenes de «{t}». 2) Juego verbal activo: Saltamos dentro de aros o damos palmadas por cada sílaba/sonido de las palabras elegidas. 3) Socialización: Dibujamos nuestra palabra favorita y la compartimos en asamblea.",
            f"1) Escucha atenta: Descubrimos objetos reales del aula vinculados a «{t}». 2) Reto sonoro: En mesas jugamos con tarjetas léxicas, palmadas e instrumentos de percusión para resolver «{t}». 3) Expresión en hoja: Plasmamos mediante dibujos los elementos con los que jugamos.",
        ]
        cies = [
            f"En asamblea comentamos: ¿Con qué palabras jugamos hoy en «{t}»? ¿Fue fácil o difícil acompañarnos con palmadas?",
            f"Reflexionamos juntos: ¿Qué aprendimos hoy en «{t}»? ¿Cuál fue la palabra o juego que más les divirtió?",
            f"Mostrando nuestras fichas preguntamos: ¿Cómo descubrimos los sonidos en «{t}»? Felicitamos la participación de todos.",
            f"En círculo final dialogamos: ¿Qué hicimos primero y qué hicimos después en «{t}»? Nos despedimos con una rima alegre.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 5. Matemática: Conteo / cantidades / seriación / agrupación / números
    if comp_id == "mat_cantidad" or any(k in tl for k in ("contamo", "contando", "cantidad", "coleccion", "colección", "numero", "número", "seriamo", "agrupamo", "mayor", "menor", "mucho", "poco", "secuencia")):
        mots = [
            f"La docente presenta una 'Canasta Sorpresa' con tapitas, frutas de juguete, bloques y tarjetas numéricas para jugar en «{t}».",
            f"El títere 'Numerín' llega con varios envases y objetos mezclados pidiendo ayuda a los niños para resolver «{t}».",
            f"Cantamos una canción de conteo con los dedos y descubrimos sobre la mesa materiales coloridos preparados para «{t}».",
            f"Presentamos una alfombra de números y una caja con pompones y pinzas para iniciar el reto matemático de «{t}».",
        ]
        sabs = [
            f"Preguntamos al grupo: ¿Qué materiales observamos? ¿Cómo podemos ordenarlos, agruparlos o contarlos en «{t}»?",
            f"Dialogamos en asamblea: ¿Dónde habrá muchos y dónde habrá pocos? ¿Cómo resolveremos juntos «{t}»?",
            f"Conversamos: ¿De qué manera podemos saber cuántos elementos hay en cada grupo durante «{t}»?",
            f"Observando los objetos preguntamos: ¿Qué criterio usaremos hoy para ordenar o contar en «{t}»?",
        ]
        acts = [
            f"1) Vivenciación corporal: Jugamos en el centro del salón agrupándonos y contando con nuestro propio cuerpo al ritmo de la pandereta. 2) Manipulación de material concreto: En mesas, cada equipo utiliza tapitas, bloques, semillas y envases para resolver «{t}» comparando y contando colecciones. 3) Representación gráfica: Dibujamos en nuestra hoja las agrupaciones o series formadas y explicamos cuántos elementos contamos.",
            f"1) Juego motor matemático: Saltamos en aros o caminos numéricos contando en voz alta junto con nuestros amigos. 2) Exploración en equipos: Usamos bandejas clasificadoras, botones grandes y tarjetas para experimentar paso a paso «{t}». 3) Verbalización y dibujo: Plasmamos con crayolas lo realizado y comentamos cómo lo ordenamos.",
            f"1) Dinámica en patio/aula: Nos ordenamos en filas y grupos según las consignas lúdicas de «{t}». 2) Trabajo con material concreto: Manipulamos cubos encajables, palitos y siluetas para agrupar, seriar o contar en «{t}». 3) Cierre gráfico: Pegamos siluetas y dibujamos el resultado de nuestro reto matemático.",
            f"1) Reto corporal: Jugamos a 'Simón dice' formando colecciones rápidas con nuestros compañeros. 2) Laboratorio matemático: Con pompones de colores, vasitos y fichas concretas desarrollamos «{t}» ayudándonos en equipo. 3) Exposición: Mostramos nuestro dibujo matemático y verbalizamos qué descubrimos.",
        ]
        cies = [
            f"En asamblea reflexionamos: ¿Cómo contamos u ordenamos los materiales hoy en «{t}»? ¿Qué fue lo que más nos gustó hacer?",
            f"Compartiendo nuestros dibujos preguntamos: ¿Qué aprendimos hoy con los materiales concretos en «{t}»? ¿Cómo lo logramos?",
            f"Dialogamos en círculo: ¿Qué estrategia usamos para resolver «{t}»? ¿Compartimos los materiales con nuestros amigos?",
            f"Con ayuda de tarjetas comentamos: ¿Para qué nos sirve aprender a contar y ordenar como hicimos en «{t}»? Nos aplaudimos con alegría.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 6. Matemática: Formas / espacio / tamaños / recorridos
    if comp_id == "mat_forma":
        mots = [
            f"La docente muestra una 'Bolsa de Exploradores' con bloques geométricos, cintas y objetos del aula de distintas formas y tamaños para «{t}».",
            f"Desplegamos un 'Mapa del Tesoro del Salón' con flechas y figuras de colores que nos invitan a jugar en «{t}».",
            f"Presentamos un dado gigante con formas y posiciones espaciales para descubrir el reto del día en «{t}».",
            f"Con una caja táctil misteriosa, los niños tocan y adivinan qué formas u objetos usaremos hoy en «{t}».",
        ]
        sabs = [
            f"Preguntamos: ¿Qué formas o tamaños tienen estos objetos? ¿A qué cosas de nuestro salón se parecen en «{t}»?",
            f"Conversamos en semicírculo: ¿Dónde están ubicados estos elementos (cerca, lejos, arriba, abajo) para jugar a «{t}»?",
            f"Dialogamos: ¿Cómo podemos construir o desplazarnos usando las formas y caminos de «{t}»?",
            f"Observando el material preguntamos: ¿Cuáles son más largos, cortos, grandes o pequeños en «{t}»?",
        ]
        acts = [
            f"1) Vivencia espacial con el cuerpo: Recorremos caminos trazados con cinta en el piso y formamos figuras o posiciones con nuestro cuerpo. 2) Construcción con material concreto: En mesas manipulamos bloques geométricos, cajas, lanas y piezas de encaje para desarrollar «{t}». 3) Representación gráfica: Dibujamos o armamos un collage con las formas y ubicaciones exploradas hoy.",
            f"1) Circuito de orientación: Nos ubicamos dentro y fuera de aros, cerca y lejos de las mesas siguiendo consignas lúdicas de «{t}». 2) Exploración concreta: Comparan tamaños, formas y longitudes usando cintas, palitos bajalenguas y figuras para resolver «{t}». 3) Dibujo creativo: Trazan en su hoja lo construido y explican qué formas utilizaron.",
            f"1) Juego corporal en equipos: Caminamos sobre siluetas gigantes en el suelo reconociendo sus lados y curvas. 2) Taller con material concreto: Clasificamos y armamos construcciones creativas vinculadas a «{t}» asociándolas con objetos reales. 3) Socialización: Presentamos nuestras creaciones y dibujamos la figura que más nos gustó.",
            f"1) Dinámica del explorador: Seguimos pistas espaciales por el aula para encontrar las piezas de «{t}». 2) Manos a la obra: Usamos geoplanos, plastilina y bloques de madera para modelar las formas y posiciones de «{t}». 3) Registro en hoja: Pintamos y decoramos nuestra ficha espacial.",
        ]
        cies = [
            f"En asamblea comentamos: ¿Qué formas, tamaños o ubicaciones descubrimos hoy en «{t}»? ¿Cómo construimos nuestros trabajos?",
            f"Mostrando nuestros dibujos reflexionamos: ¿Qué aprendimos al explorar el espacio y los objetos en «{t}»? ¿Qué fue lo más divertido?",
            f"Dialogamos en ronda: ¿Qué materiales usamos para resolver «{t}»? ¿En qué objetos de casa o del aula vemos estas formas?",
            f"Celebramos nuestros logros preguntando: ¿Cómo trabajamos en equipo durante «{t}»? Nos despedimos con un fuerte aplauso.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 7. Arte / música / danza / pintura / dramatización
    if comp_id == "com_arte":
        mots = [
            f"La docente ambienta el aula con una melodía alegre y abre un cofre artístico con pinturas, pañuelos e instrumentos para «{t}».",
            f"Nos colocamos mandiles de pequeños artistas y descubrimos una mesa llena de colores, texturas y materiales para crear en «{t}».",
            f"Escuchamos ritmos festivos con cajón y pandereta detrás de una cortina decorada para dar inicio a «{t}».",
            f"Abrimos el 'Baúl de la Creatividad' con accesorios, cintas y elementos plásticos preparados para «{t}».",
        ]
        sabs = [
            f"Preguntamos: ¿Qué materiales o sonidos descubrimos hoy? ¿Qué nos gustaría crear o expresar en «{t}»?",
            f"Conversamos en asamblea: ¿Cómo nos sentimos al escuchar esta música o ver estos colores para «{t}»?",
            f"Dialogamos: ¿De qué manera podemos combinar estos materiales artísticos en «{t}» cuidando el aula?",
            f"Preguntamos al grupo: ¿Qué pasos, trazos o diseños imaginan que podemos hacer juntos en «{t}»?",
        ]
        acts = [
            f"1) Exploración sensorial: Manipulamos libremente los materiales o escuchamos los ritmos sintiendo texturas, sonidos y colores de «{t}». 2) Creación y expresión artística: Desarrollamos con libertad y alegría «{t}» mediante la pintura, el baile, el canto o el collage creativo. 3) Galería y socialización: Exhibimos nuestras obras o presentaciones en un círculo festivo y comentamos lo que expresamos.",
            f"1) Asamblea artística: Observamos los insumos preparados y acordamos compartirlos con armonía. 2) Manos al arte: Cada niño experimenta combinando colores, técnicas gráfico-plásticas o movimientos rítmicos para dar vida a «{t}». 3) Exposición en mural: Colocamos nuestras creaciones en el panel del salón y valoramos el talento de cada compañero.",
            f"1) Despertar expresivo: Calentamos nuestras manos y cuerpo al compás de una canción motivadora. 2) Taller vivencial: En equipos creamos, decoramos o bailamos desarrollando paso a paso «{t}» con entusiasmo. 3) Círculo de apreciación: Compartimos cómo elaboramos nuestro proyecto artístico y cómo nos sentimos.",
            f"1) Contacto con los materiales: Descubrimos las posibilidades expresivas de las pinturas, papeles o instrumentos para «{t}». 2) Producción creativa: Plasmamos nuestra imaginación en «{t}» acompañados de música suave. 3) Cierre festivo: Presentamos con orgullo nuestro trabajo terminado a toda la clase.",
        ]
        cies = [
            f"En asamblea artística comentamos: ¿Cómo nos sentimos al expresarnos hoy en «{t}»? ¿Qué materiales o ritmos nos gustaron más?",
            f"Observando nuestra galería reflexionamos: ¿Qué creamos hoy en «{t}»? ¿Cómo cuidamos y compartimos los materiales?",
            f"En ronda final dialogamos: ¿Qué fue lo más hermoso de participar juntos en «{t}»? Nos brindamos un aplauso cariñoso.",
            f"Compartimos con alegría: ¿Qué le contaremos a nuestra familia sobre lo que creamos hoy en «{t}»?",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 8. Personal Social: Convivencia / identidad / emociones / acuerdos / inclusión
    if comp_id in ("ps_convive", "ps_identidad"):
        mots = [
            f"La docente presenta una breve dramatización con dos títeres amigos que aprenden a ayudarse y valorarse en «{t}».",
            f"Pasamos por el círculo la 'Caja del Espejo Mágico', donde cada niño descubre lo valioso y especial que es para «{t}».",
            f"Mostramos láminas grandes ilustradas sobre momentos de amistad, buen trato y colaboración vinculados a «{t}».",
            f"Entonamos una canción sobre la amistad y el respeto mientras descubrimos un mural en blanco para construir «{t}».",
        ]
        sabs = [
            f"Conversamos en asamblea: ¿Qué ocurrió con los títeres/imágenes? ¿Por qué es importante lo que veremos hoy en «{t}»?",
            f"Preguntamos al grupo: ¿Cómo nos sentimos cuando nos tratan con cariño y nos incluyen en «{t}»?",
            f"Dialogamos: ¿Qué cualidades nos hacen únicos y cómo podemos convivir en armonía durante «{t}»?",
            f"En semicírculo preguntamos: ¿Qué acuerdos o acciones de buen trato practicaremos hoy en «{t}»?",
        ]
        acts = [
            f"1) Diálogo y reflexión: Conversamos en asamblea sobre situaciones cotidianas del aula relacionadas con «{t}», identificando acciones de respeto y empatía. 2) Dinámica vivencial cooperativa: Participamos en un juego integrador por parejas y equipos donde nos ayudamos mutuamente y valoramos nuestras cualidades. 3) Compromiso y dibujo: Elaboramos un mural con nuestras huellas y dibujos asumiendo compromisos de buen trato.",
            f"1) Rueda de emociones y saberes: Cada niño expresa cómo se siente y qué piensa sobre «{t}» usando tarjetas o un muñeco portavoz. 2) Juego de convivencia: Realizamos desafíos cooperativos en el salón practicando la inclusión, los turnos y las palabras mágicas. 3) Creación simbólica: Decoramos corazones o siluetas con nuestro nombre para el panel de la amistad.",
            f"1) Observación de casos: Analizamos juntos láminas de convivencia sobre «{t}» proponiendo soluciones afectuosas. 2) Acción en equipo: Trabajamos unidos en una actividad práctica de colaboración y cuidado de nuestro espacio escolar. 3) Expresión gráfica: Dibujamos cómo practicamos el respeto con nuestros amigos hoy.",
            f"1) Asamblea del corazón: Reconocemos nuestras cualidades y las de nuestros compañeros en torno a «{t}». 2) Vivencia grupal: Compartimos una dinámica festiva de integración donde todos tienen un rol importante. 3) Cartel del aula: Estampamos nuestras manitos alrededor de los acuerdos aprendidos.",
        ]
        cies = [
            f"En círculo reflexionamos: ¿Qué aprendimos hoy sobre el buen trato y la convivencia en «{t}»? ¿Cómo nos sentimos al trabajar unidos?",
            f"Observando nuestro mural comentamos: ¿Qué compromiso asumimos hoy en «{t}»? ¿Por qué todos somos importantes en el salón?",
            f"Dialogamos con afecto: ¿Qué fue lo que más nos gustó compartir con nuestros compañeros en «{t}»? Nos damos un abrazo grupal.",
            f"En asamblea final respondemos: ¿Cómo practicaremos en el aula y en casa lo aprendido hoy en «{t}»?",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 9. Psicomotricidad
    if comp_id == "psico_motricidad":
        mots = [
            f"En la sala o patio, realizamos un calentamiento divertido con música rítmica y descubrimos los aros, conos y colchonetas para «{t}».",
            f"La docente agita una pandereta mágica: caminamos lento como tortugas y saltamos como conejitos preparándonos para «{t}».",
            f"Desplegamos cintas y telas multicolores en el patio invitando a los niños a mover todo el cuerpo en «{t}».",
            f"Iniciamos con un cuento motor corto imitando movimientos de animales aventureros rumbo a «{t}».",
        ]
        sabs = [
            f"Preguntamos: ¿Qué movimientos podemos hacer con nuestro cuerpo en este circuito de «{t}»? ¿Cómo nos cuidaremos al jugar?",
            f"Dialogamos en ronda: ¿Qué partes de nuestro cuerpo moveremos hoy en «{t}»? Recordamos nuestros acuerdos de seguridad.",
            f"Conversamos: ¿Cómo podemos mantener el equilibrio y coordinar nuestros pasos usando los materiales de «{t}»?",
            f"Observando las estaciones preguntamos: ¿De qué formas creativas podemos pasar por cada reto de «{t}»?",
        ]
        acts = [
            f"1) Expresividad motriz: Recorremos libremente y en circuito las estaciones de equilibrio, saltos en aros, reptado y lanzamientos desarrollando «{t}». 2) Relajación y vuelta a la calma: Recostados en colchonetas respiramos suave como un globo que se infla y desinfla escuchando música instrumental. 3) Representación gráfico-plástica: En hojas dibujamos o modelamos con plastilina el movimiento que más disfrutamos.",
            f"1) Juego motor activo: Experimentamos desplazamientos a distintas velocidades, giros y coordinación corporal con pelotas y cintas en «{t}». 2) Respiración consciente: Sentados en círculo sentimos los latidos de nuestro corazón y relajamos brazos y piernas. 3) Dibujo vivencial: Plasmamos con crayolas cómo se movió nuestro cuerpo hoy.",
            f"1) Circuito de aventuras: Superamos con autonomía túneles, líneas de piso y obstáculos suaves preparados para «{t}». 2) Momento de calma: Realizamos estiramientos suaves acompañados del sonido de una plumita o campana. 3) Socialización gráfica: Dibujamos la estación favorita del circuito y la mostramos al grupo.",
            f"1) Dinámica corporal cooperativa: Jugamos con telas, aros y caminos motores ayudándonos entre amigos en «{t}». 2) Relajación sensorial: Cerramos los ojos unos instantes escuchando sonidos suaves de la naturaleza. 3) Expresión en papel: Representamos mediante el dibujo nuestra aventura motriz.",
        ]
        cies = [
            f"En asamblea comentamos: ¿Qué movimientos realizamos hoy en «{t}»? ¿Cómo se sintió nuestro cuerpo al jugar y al relajarnos?",
            f"Mostrando nuestros dibujos preguntamos: ¿Qué estación del juego motriz «{t}» les gustó más y cómo cuidamos a nuestros amigos?",
            f"Reflexionamos juntos: ¿Qué partes de nuestro cuerpo usamos hoy en «{t}»? Felicitamos la energía y el respeto de todos.",
            f"En círculo final dialogamos: ¿Qué reto motriz logramos superar hoy en «{t}»? Nos despedimos con un aplauso alegre.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 10. Ciencia y Tecnología: Indagación / experimentos / naturaleza
    if comp_id == "cyt_indaga":
        mots = [
            f"La docente se pone lentes de 'Científica Curiosa' y presenta una bandeja con lupas, envases y elementos reales para investigar «{t}».",
            f"Llega al salón el 'Maletín del Explorador' con muestras naturales y una pregunta misteriosa sobre «{t}».",
            f"Mostramos una caja sensorial donde los niños tocan y huelen pistas antes de descubrir el experimento de «{t}».",
            f"Un títere investigador presenta recipientes transparentes e insumos seguros invitando a descubrir qué ocurrirá en «{t}».",
        ]
        sabs = [
            f"Preguntamos en asamblea: ¿Qué observamos en la mesa? ¿Qué creen que pasará si experimentamos hoy en «{t}»?",
            f"Dialogamos: ¿Qué sabemos acerca de estos elementos de «{t}»? Anotamos las hipótesis de los niños en un papelote.",
            f"Conversamos con curiosidad: ¿Por qué ocurrirá este fenómeno en «{t}»? ¿Cómo podemos comprobarlo?",
            f"Preguntamos al grupo: ¿Qué materiales e instrumentos usaremos para investigar «{t}» como pequeños científicos?",
        ]
        acts = [
            f"1) Formulación de hipótesis: Planteamos la pregunta investigable sobre «{t}» y registramos las predicciones de los niños en la pizarra. 2) Experimentación y observación: En equipos exploran los materiales con lupas y recipientes, observando atentamente los cambios, texturas o reacciones. 3) Registro y conclusiones: Comparamos lo ocurrido con nuestras ideas iniciales y dibujamos el antes y después en nuestra ficha científica.",
            f"1) Problematización: Observamos de cerca las muestras de «{t}» y proponemos cómo investigarlas. 2) Acción experimental: Manipulamos paso a paso los insumos en nuestras mesas registrando colores, formas o transformaciones. 3) Comunicación de hallazgos: Exponemos nuestros dibujos explicando qué descubrimos hoy.",
            f"1) Pregunta curiosa: Dialogamos sobre nuestras dudas e ideas previas en torno a «{t}». 2) Exploración sensorial y científica: Usamos instrumentos sencillos para experimentar y comprobar nuestras hipótesis en equipo. 3) Conclusión gráfica: Elaboramos un mural con los resultados de nuestra indagación.",
            f"1) Predicciones en equipo: Anticipamos qué sucederá con los materiales de «{t}». 2) Manos a la ciencia: Realizamos la experiencia práctica guiada por la docente observando cada detalle con asombro. 3) Socialización: Dibujamos nuestro descubrimiento y recibimos una estrellita de investigadores.",
        ]
        cies = [
            f"En asamblea científica reflexionamos: ¿Qué descubrimos hoy al investigar «{t}»? ¿Se cumplieron nuestras hipótesis iniciales?",
            f"Mostrando nuestras fichas comentamos: ¿Qué pasos seguimos en el experimento de «{t}»? ¿Qué fue lo que más nos sorprendió?",
            f"Dialogamos en círculo: ¿Cómo usamos las lupas y materiales hoy en «{t}»? ¿Qué le contaremos en casa sobre este descubrimiento?",
            f"Concluimos preguntando: ¿Por qué fue importante observar y experimentar en «{t}»? Nos aplaudimos como grandes investigadores.",
        ]
        return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}

    # 11. Comunicación Oral general contextualizado al título
    mots = [
        f"La docente presenta una 'Caja Sorpresa' con láminas grandes y objetos reales relacionados con «{t}», invitando a descubrirlos con una adivinanza.",
        f"Presentamos el 'Micrófono Mágico' y una ruleta de imágenes sobre «{t}» para motivar la participación de todos en asamblea.",
        f"Un peluche viajero llega al salón con fotografías y tarjetas curiosas para abrir la conversación acerca de «{t}».",
        f"Mostramos un mural ilustrado cubierto con pistas de colores que los niños van destapando para descubrir el tema «{t}».",
    ]
    sabs = [
        f"En semicírculo preguntamos: ¿Qué observamos en las imágenes? ¿Qué sabemos o hemos vivido acerca de «{t}»?",
        f"Dialogamos con el grupo: ¿Por qué será importante conversar hoy sobre «{t}»? ¿Qué ideas quieren compartir?",
        f"Con la pelota preguntona conversamos: ¿Qué experiencias tenemos sobre «{t}»? Anotamos sus aportes en un papelote.",
        f"Preguntamos con entusiasmo: ¿Qué nos gustaría aprender y dialogar hoy en «{t}»?",
    ]
    acts = [
        f"1) Antes del diálogo: Nos organizamos en semicírculo, recordamos escuchar con atención al compañero y observamos las láminas de «{t}». 2) Durante el diálogo: Cada niño expresa espontáneamente sus ideas, vivencias y propuestas sobre «{t}», mientras la docente las registra con dibujos sencillos en un organizador visual. 3) Después del diálogo: Dibujamos en una hoja lo que más nos gustó conversar hoy y lo exponemos al grupo.",
        f"1) Apertura en asamblea: Exploramos los materiales y tarjetas disparadoras de «{t}». 2) Intercambio oral: Usando el micrófono mágico, comentamos por turnos nuestras opiniones, preguntas y experiencias sobre «{t}» en un clima de confianza. 3) Representación gráfica: Plasmamos con crayolas nuestra idea principal para el mural del salón.",
        f"1) Observación guiada: Describimos las escenas presentadas sobre «{t}» en la pizarra. 2) Dinámica comunicativa: Participamos en juegos de expresión oral y diálogo grupal construyendo juntos un mapa de ideas sobre «{t}». 3) Socialización: Presentamos brevemente nuestro dibujo a los amigos de nuestra mesa.",
        f"1) Preparación: Acordamos levantar la mano y esperar nuestro turno para hablar sobre «{t}». 2) Rueda de conversación: Compartimos saberes y anécdotas vinculadas a «{t}» apoyándonos en gestos y vocabulario cotidiano. 3) Cierre gráfico: Decoramos nuestra ficha temática y leemos juntos las ideas del papelote.",
    ]
    cies = [
        f"En asamblea reflexionamos: ¿Sobre qué conversamos hoy en «{t}»? ¿Cómo nos sentimos al expresar nuestras ideas y escuchar a los amigos?",
        f"Observando nuestro papelote preguntamos: ¿Qué aprendimos hoy con los aportes de todos en «{t}»? ¿Qué fue lo que más nos gustó?",
        f"En ronda final comentamos: ¿Por qué fue importante dialogar sobre «{t}»? La docente felicita con afecto la participación del grupo.",
        f"Con el dado de la reflexión respondemos: ¿Qué hicimos hoy en «{t}» y qué le contaremos a nuestra familia al llegar a casa?",
    ]
    return {"mot": mots[v], "sab": sabs[v], "act": acts[v], "cie": cies[v]}


def _instant_pedagogical_fields(
    titulo: str,
    taller: str,
    edad: str,
    nombre_proyecto: str,
    chosen_comp: Dict[str, Any],
    variant: int = 0,
) -> Dict[str, Any]:
    """
    Compositor pedagógico instantáneo (<0.05s) contextualizado al título, taller, edad y área MINEDU.
    Incluye 4 variantes pedagógicas completas por competencia para que el botón 'Regenerar'
    entregue siempre una propuesta didáctica renovada, creativa y 100% alineada al CNEB.
    """
    t_clean = titulo.strip()
    comp_id = str(chosen_comp["id"])
    proy_ref = f" en el marco del proyecto «{nombre_proyecto}»" if nombre_proyecto else ""
    v = abs(int(variant or 0)) % 4

    if comp_id == "mat_cantidad":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas resuelvan situaciones lúdicas relacionadas con «{t_clean}», "
                    f"manipulando material concreto, comparando colecciones y expresando con sus propias palabras las cantidades{proy_ref}."
                ),
                "des": (
                    f"Utiliza el conteo espontáneo, comparaciones y seriaciones con material concreto del aula ({edad}) "
                    f"durante la experiencia «{t_clean}», comunicando qué hizo y cómo ordenó o agrupó los elementos."
                ),
                "crit": [
                    f"Manipula y agrupa objetos concretos para resolver el reto propuesto en «{t_clean}».",
                    "Expresa con sus propias palabras relaciones de cantidad o secuencia al explicar su trabajo.",
                    "Participa con entusiasmo en los juegos matemáticos respetando el turno de sus compañeros.",
                ],
                "evid": f"Agrupaciones y seriaciones con material concreto y representación gráfica mediante dibujo sobre «{t_clean}».",
                "mot": (
                    f"La docente presenta en asamblea una 'canasta misteriosa' con bloques, tapitas de colores, semillas y tarjetas, "
                    f"invitando a descubrir qué hay dentro y planteando el reto lúdico del día sobre «{t_clean}»."
                ),
                "act": (
                    f"1) Vivenciación corporal: Jugamos en el patio o centro del aula formando grupos y secuencias con nuestro propio cuerpo al ritmo de pandereta. "
                    f"2) Manipulación de material concreto: En mesas de trabajo, cada equipo recibe tapitas, bloques lógicos, palitos y envases para experimentar y resolver «{t_clean}» con acompañamiento de la docente. "
                    f"3) Representación gráfica y verbalización: Cada niño dibuja en su hoja lo que ordenó o contó y comenta a sus compañeros cómo lo logró."
                ),
                "rec": [
                    "Canasta sorpresa con materiales concretos",
                    "Tapitas de colores, bloques lógicos y semillas",
                    "Tarjetas numéricas y siluetas ilustradas",
                    "Papelotes, hojas bond, crayolas y plumones",
                    "Pandereta o equipo de sonido",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas descubran nociones de cantidad, orden y agrupación mediante el juego «{t_clean}», "
                    f"usando cuantificadores ('muchos', 'pocos', 'más que', 'menos que') y conteo espontáneo{proy_ref}."
                ),
                "des": (
                    f"Establece relaciones entre objetos de su entorno según sus características perceptuales ({edad}) al agrupar, "
                    f"comparar y contar colecciones durante «{t_clean}», representándolas con material concreto y dibujos."
                ),
                "crit": [
                    f"Agrupa y compara colecciones de objetos según criterios propios o sugeridos en «{t_clean}».",
                    "Utiliza cuantificadores y el conteo espontáneo para describir sus agrupaciones.",
                    "Representa mediante el dibujo o modelado la solución del reto matemático.",
                ],
                "evid": f"Colecciones clasificadas en bandejas, conteo verbal y ficha creativa de registro sobre «{t_clean}».",
                "mot": (
                    f"El títere 'Numerín' llega al salón con una mochila llena de objetos mezclados y pide ayuda a los niños y niñas "
                    f"para organizarlos jugando a «{t_clean}»."
                ),
                "act": (
                    f"1) Juego motor en el patio: Nos desplazamos como trenes y al sonar el silbato nos agrupamos dentro de aros de colores según la consigna. "
                    f"2) Exploración con material estructurado y no estructurado: En equipos usan bandejas clasificadoras, cuentas, botones grandes y ganchos de ropa para realizar «{t_clean}». "
                    f"3) Socialización y registro:Modelan con plastilina o dibujan las colecciones formadas y explican en asamblea dónde hay más o menos elementos."
                ),
                "rec": [
                    "Títere 'Numerín' y mochila viajera",
                    "Aros de colores y silbato",
                    "Bandejas clasificadoras, ganchos de ropa y botones grandes",
                    "Plastilina, hojas bond y plumones gruesos",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas experimenten el conteo, la correspondencia y el ordenamiento de objetos "
                    f"participando activamente en la tiendita/feria lúdica de «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Realiza seriaciones, correspondencias y conteos de hasta 10 elementos en situaciones cotidianas de juego ({edad}) "
                    f"vinculadas a «{t_clean}», explicando los pasos que siguió."
                ),
                "crit": [
                    f"Realiza conteos y correspondencias uno a uno con seguridad durante «{t_clean}».",
                    "Ordena elementos siguiendo un criterio (tamaño, cantidad o secuencia).",
                    "Comparte los materiales matemáticos de su mesa con alegría y respeto.",
                ],
                "evid": f"Juego de roles matemático con conteo de elementos reales y cartel gráfico grupal de «{t_clean}».",
                "mot": (
                    f"Entonamos la canción 'Contando con mis deditos' acompañados de claves rítmicas y descubrimos una mesa cubierta "
                    f"con un mantel mágico que guarda los elementos de «{t_clean}»."
                ),
                "act": (
                    f"1) Vivencia con el cuerpo: Saltamos sobre una alfombra numérica gigante contando en voz alta cada paso junto con nuestros amigos. "
                    f"2) Reto en equipos: Utilizamos pompones, pinzas, vasitos numerados y tarjetas ilustradas para desarrollar paso a paso «{t_clean}». "
                    f"3) Expresión gráfica: Pegamos siluetas y dibujamos en nuestro cuaderno de experiencias las cantidades descubiertas hoy."
                ),
                "rec": [
                    "Alfombra o camino numérico de piso",
                    "Mantel mágico y claves rítmicas",
                    "Pompones de colores, pinzas y vasitos numerados",
                    "Siluetas autoadhesivas, goma y hojas de trabajo",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas desarrollen su pensamiento matemático ordenando, seriando y contando elementos "
                    f"a través de la aventura lúdica «{t_clean}», comunicando sus descubrimientos{proy_ref}."
                ),
                "des": (
                    f"Usa estrategias de conteo y comparación de cantidades o pesos ({edad}) al explorar materiales concretos "
                    f"en «{t_clean}», expresando nociones como 'antes', 'después', 'muchos' o 'pocos'."
                ),
                "crit": [
                    f"Resuelve el desafío de «{t_clean}» empleando estrategias propias de conteo y orden.",
                    "Verbaliza el criterio que utilizó para agrupar o seriar sus materiales.",
                    "Escucha y valora las estrategias utilizadas por sus compañeros.",
                ],
                "evid": f"Construcción de series/colecciones con material reciclado y exposición breve de su dibujo sobre «{t_clean}».",
                "mot": (
                    f"La docente narra un breve cuento interactivo con figuras imantadas en la pizarra donde los personajes "
                    f"necesitan resolver el desafío de «{t_clean}»."
                ),
                "act": (
                    f"1) Dinámica corporal: Jugamos a 'Simón dice' formando filas del más pequeño al más grande y contando cuántos integrantes hay. "
                    f"2) Laboratorio matemático: Con cubos encajables, chapitas, conos y regletas caseras, los niños experimentan libremente y luego resuelven «{t_clean}». "
                    f"3) Cierre gráfico: En medio papelote por equipo, estampan y dibujan las cantidades trabajadas para exponerlas en el museo matemático del aula."
                ),
                "rec": [
                    "Figuras imantadas y pizarra acrílica",
                    "Cubos encajables, chapitas y conos decorados",
                    "Témperas para sellos, papelotes y crayolas",
                    "Carteles con números y cuantificadores",
                ],
            },
        ]
    elif comp_id == "mat_forma":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas exploren formas, tamaños y ubicaciones espaciales a través de «{t_clean}», "
                    f"relacionándolas con los objetos de su entorno cotidiano{proy_ref}."
                ),
                "des": (
                    f"Relaciona objetos del aula con formas geométricas y nociones espaciales ({edad}) al participar en «{t_clean}», "
                    "representándolas con su cuerpo, material concreto y dibujos."
                ),
                "crit": [
                    f"Identifica y relaciona formas o tamaños usando material concreto en «{t_clean}».",
                    "Comunica dónde ubicó los objetos y qué características observó.",
                    "Colabora con sus compañeros cuidando los materiales del aula.",
                ],
                "evid": f"Construcciones con figuras/objetos concretos y ficha gráfica sobre «{t_clean}».",
                "mot": (
                    f"La docente saca de una bolsa mágica siluetas grandes y objetos cotidianos del aula, "
                    f"cantando una canción motivadora para invitar a ser exploradores en «{t_clean}»."
                ),
                "act": (
                    f"1) Exploración corporal: Caminamos sobre cintas en el piso reconociendo recorridos y formas con el cuerpo. "
                    f"2) Juego con material concreto: Clasificamos y construimos libremente en equipos desarrollando «{t_clean}» y asociándolo con objetos reales del salón. "
                    f"3) Representación: Armamos una creación colectiva en un mural y dibujamos lo que más nos gustó."
                ),
                "rec": [
                    "Bolsa mágica con siluetas grandes",
                    "Bloques y figuras geométricas de madera o microporoso",
                    "Cinta masking tape de colores",
                    "Hojas bond, goma y crayolas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas se orienten en el espacio y reconozcan desplazamientos y longitudes "
                    f"('cerca', 'lejos', 'adelante', 'atrás', 'largo', 'corto') jugando en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Expresa la ubicación de personas y objetos en el espacio y realiza desplazamientos ({edad}) "
                    f"durante «{t_clean}», utilizando material concreto y representaciones gráficas."
                ),
                "crit": [
                    f"Realiza desplazamientos y ubica objetos usando nociones espaciales en «{t_clean}».",
                    "Compara longitudes o formas entre dos o más elementos del aula.",
                    "Explica el recorrido o construcción que realizó con su equipo.",
                ],
                "evid": f"Maqueta o recorrido espacial construido en equipo y dibujo del trayecto en «{t_clean}».",
                "mot": (
                    f"Recibimos el 'Mapa del Tesoro del Aula' con pistas ilustradas que nos invitan a movernos y descubrir "
                    f"el reto espacial de «{t_clean}»."
                ),
                "act": (
                    f"1) Circuito vivencial: Nos convertimos en exploradores pasando por túneles, cerca de las mesas y lejos de la puerta siguiendo flechas de colores. "
                    f"2) Construcción concreta: En mesas usamos bloques de construcción, cintas métricas infantiles, lanas y cajas para representar «{t_clean}». "
                    f"3) Dibujo del mapa: Cada niño traza con crayolas el recorrido y las formas que utilizó en su construcción."
                ),
                "rec": [
                    "Mapa del tesoro ilustrado y flechas de piso",
                    "Túnel psicomotriz, cajas y bloques de construcción",
                    "Lanas de diferentes longitudes y cintas de colores",
                    "Cartulinas, crayolas y stickers",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas creen construcciones creativas combinando formas bidimensionales y tridimensionales "
                    f"durante la experiencia «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Modela y construye objetos de su entorno empleando figuras y cuerpos geométricos ({edad}) "
                    f"en «{t_clean}», describiendo sus formas y tamaños con vocabulario cotidiano."
                ),
                "crit": [
                    f"Combina diversas formas y bloques para crear figuras vinculadas a «{t_clean}».",
                    "Describe las características (lados, curvas, tamaños) de los materiales que usó.",
                    "Participa activamente en el orden y cuidado de las piezas geométricas.",
                ],
                "evid": f"Collage y construcción tridimensional con formas geométricas sobre «{t_clean}».",
                "mot": (
                    f"Presentamos una 'Caja de Sombras' donde los niños adivinan a qué figura u objeto pertenece cada silueta "
                    f"relacionada con «{t_clean}»."
                ),
                "act": (
                    f"1) Juego corporal: En grupos de 3 o 4 niños formamos figuras grandes en el suelo tomándonos de las manos o usando cintas elásticas. "
                    f"2) Taller de tangram y bloques: Manipulan piezas de tangram infantil, palitos bajalenguas y plastilina para armar «{t_clean}». "
                    f"3) Collage geométrico: Pegan figuras de papel de colores creando una escena libre y la presentan en asamblea."
                ),
                "rec": [
                    "Caja de siluetas y linterna",
                    "Cintas elásticas y tangram infantil gigante",
                    "Palitos bajalenguas, plastilina y bloques",
                    "Figuras de papel lustre, goma y hojas bond",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas comparen tamaños, longitudes y posiciones de los objetos del entorno "
                    f"mediante retos cooperativos en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Emplea estrategias de ensayo y error al encajar, medir y ubicar elementos ({edad}) "
                    f"durante «{t_clean}», verbalizando sus hallazgos frente al grupo."
                ),
                "crit": [
                    f"Explora y compara tamaños o ubicaciones espaciales en «{t_clean}».",
                    "Usa expresiones espaciales ('arriba', 'abajo', 'dentro', 'fuera', 'al lado') con pertinencia.",
                    "Muestra iniciativa y creatividad al representar gráficamente lo aprendido.",
                ],
                "evid": f"Juego de encaje/ubicación espacial y lámina decorada por los niños sobre «{t_clean}».",
                "mot": (
                    f"Un dado gigante con íconos de formas y posiciones gira en el centro de la alfombra para dar inicio "
                    f"a la dinámica de «{t_clean}»."
                ),
                "act": (
                    f"1) Dinámica con aros y telas: Nos ubicamos dentro, fuera, cerca y lejos de los aros siguiendo el ritmo de las claves. "
                    f"2) Experimentación en mesas: Con geoplanos caseros, ligas de colores y bloques de madera resolvemos los retos de «{t_clean}». "
                    f"3) Socialización: Dibujamos nuestras creaciones y compartimos qué figura fue la más divertida de armar."
                ),
                "rec": [
                    "Dado gigante ilustrado",
                    "Aros, telas y claves musicales",
                    "Geoplanos infantiles y ligas de colores",
                    "Hojas bond, lápices y colores",
                ],
            },
        ]
    elif comp_id == "com_lee":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas observen ilustraciones, anticipen de qué trata el texto y comprendan su mensaje "
                    f"durante la actividad «{t_clean}», expresando sus ideas y preferencias{proy_ref}."
                ),
                "des": (
                    f"Identifica características de personas, personajes u objetos a partir de las ilustraciones y símbolos que observa ({edad}) "
                    f"en «{t_clean}», formulando predicciones sencillas y comentando lo que comprendió."
                ),
                "crit": [
                    f"Observa con atención las imágenes e indicios del texto trabajado en «{t_clean}».",
                    "Formula hipótesis sobre el contenido y responde preguntas sencillas de comprensión.",
                    "Expresa con sus palabras qué le gustó o qué mensaje descubrió.",
                ],
                "evid": f"Participación oral en la lectura de imágenes, predicciones registradas en papelote y dibujo sobre «{t_clean}».",
                "mot": (
                    f"La docente presenta un sobre gigante decorado que contiene láminas o el texto cubierto parcialmente con un pañuelo, "
                    f"despertando la curiosidad con preguntas: ¿Qué creen que habrá aquí? ¿Para qué nos servirá en «{t_clean}»?"
                ),
                "act": (
                    f"1) Antes de la lectura: Descubrimos juntos las imágenes del texto/lámina de «{t_clean}» y anotamos en la pizarra las predicciones de los niños. "
                    f"2) Durante la lectura: Leemos con entonación expresiva señalando las ilustraciones y haciendo pausas para dialogar sobre lo que sucede. "
                    f"3) Después de la lectura: Contrastamos nuestras hipótesis iniciales, comentamos el mensaje principal y realizamos un dibujo creativo."
                ),
                "rec": [
                    "Sobre gigante motivador y pañuelo de colores",
                    "Afiche, cuento ilustrado o láminas grandes de lectura",
                    "Papelote para registro de hipótesis",
                    "Hojas de dibujo, colores y témperas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas reconstruyan la secuencia de una historia o texto ilustrado sobre «{t_clean}», "
                    f"realizando inferencias sencillas y opinando sobre las acciones de los personajes{proy_ref}."
                ),
                "des": (
                    f"Dice de qué tratará, cómo continuará o cómo terminará el texto a partir de las ilustraciones ({edad}) "
                    f"que observa antes y durante la lectura de «{t_clean}»."
                ),
                "crit": [
                    f"Ordena secuencialmente las escenas o imágenes del texto leído en «{t_clean}».",
                    "Infiere emociones o motivos de los personajes a partir de las ilustraciones.",
                    "Opina espontáneamente sobre lo que más le impactó del texto.",
                ],
                "evid": f"Secuencia de tarjetas ilustradas ordenadas en equipo y representación del personaje favorito de «{t_clean}».",
                "mot": (
                    f"Se abre el 'Teatro Kamishibai' (teatrino de papel) con música suave de campanitas para presentar la portada "
                    f"de «{t_clean}»."
                ),
                "act": (
                    f"1) Antes de la lectura: Observamos la portada en el Kamishibai y conversamos sobre quiénes serán los personajes y dónde ocurrirá la historia. "
                    f"2) Durante la lectura: Deslizamos cada lámina narrando con voces caracterizadas e invitando a los niños a predecir qué pasará en la siguiente escena. "
                    f"3) Después de la lectura: En equipos ordenan 3 o 4 tarjetas secuenciales de «{t_clean}», reconstruyen la historia con sus propias palabras y colorean su escena favorita."
                ),
                "rec": [
                    "Teatrino Kamishibai y campanita musical",
                    "Láminas secuenciales grandes de la lectura",
                    "Tarjetas de secuencia por equipos",
                    "Crayolas, hojas bond y limpiatipo",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas interpreten íconos, carteles, recetas o pictogramas presentes en «{t_clean}», "
                    f"descubriendo que los textos e imágenes transmiten mensajes útiles para nuestra vida diaria{proy_ref}."
                ),
                "des": (
                    f"Demuestra comprensión de las ilustraciones y de algunos símbolos o palabras conocidas ({edad}) "
                    f"al explorar el texto iconoverbal de «{t_clean}»."
                ),
                "crit": [
                    f"Relaciona las imágenes y pictogramas con las palabras clave en «{t_clean}».",
                    "Identifica información explícita (qué dice, quién aparece, qué pasos seguir).",
                    "Participa con entusiasmo en el juego de lectura compartida.",
                ],
                "evid": f"Lectura colectiva de pictogramas/afiche y elaboración de un marcador o ficha gráfica sobre «{t_clean}».",
                "mot": (
                    f"Un 'Cartero Amigo' toca la puerta del salón y entrega un pergamino enrollado con cintas de colores "
                    f"que contiene el texto con pictogramas de «{t_clean}»."
                ),
                "act": (
                    f"1) Antes de la lectura: Exploramos la silueta del texto (título grande, imágenes, viñetas) y preguntamos ¿Qué tipo de texto será? "
                    f"2) Durante la lectura: Jugamos a 'Leer con imágenes': la docente lee las palabras y los niños completan en voz alta los pictogramas de «{t_clean}». "
                    f"3) Después de la lectura: Ubicamos palabras o imágenes clave encerrándolas con plumones de colores y dibujamos el mensaje aprendido."
                ),
                "rec": [
                    "Bolso de cartero y pergamino con cintas",
                    "Papelote con texto iconoverbal (pictogramas)",
                    "Tarjetas léxicas e imágenes desglosables",
                    "Plumones, hojas bond y crayolas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas disfruten de la lectura placentera en «{t_clean}», identificando información "
                    f"explícita y conectando el relato con sus propias vivencias familiares y de aula{proy_ref}."
                ),
                "des": (
                    f"Expresa sus gustos y preferencias en relación con los textos leídos ({edad}) en «{t_clean}», "
                    "a partir de su propia experiencia y de las ilustraciones observadas."
                ),
                "crit": [
                    f"Reconoce personajes, lugares y hechos principales en «{t_clean}».",
                    "Relaciona lo leído con situaciones que ha vivido en casa o en el jardín.",
                    "Escucha atentamente la lectura respetando los turnos de comentario.",
                ],
                "evid": f"Diálogo literario en alfombra y modelado/dibujo sobre la enseñanza de «{t_clean}».",
                "mot": (
                    f"Nos reunimos en la 'Alfombra Mágica de los Cuentos' con cojines y una lupa gigante de cartón para buscar pistas "
                    f"en las ilustraciones de «{t_clean}»."
                ),
                "act": (
                    f"1) Antes de la lectura: Con la lupa curiosa observamos los detalles de las imágenes de «{t_clean}» y lanzamos nuestras ideas sobre el tema. "
                    f"2) Durante la lectura: Acompañamos la lectura con efectos sonoros hechos con nuestras palmas y voces mientras seguimos el recorrido del texto. "
                    f"3) Después de la lectura: Jugamos al 'Dado Preguntón' (¿Quién apareció?, ¿Qué pasó primero?, ¿Qué te gustó más?) y plasmamos nuestra respuesta en una hoja artística."
                ),
                "rec": [
                    "Alfombra, cojines y lupa gigante de cartón",
                    "Dado preguntón de comprensión lectora",
                    "Texto ilustrado o álbum de imágenes en gran formato",
                    "Hojas de colores, témperas y pinceles",
                ],
            },
        ]
    elif comp_id == "com_escribe":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas expresen sus ideas creativas y produzcan textos a su manera (dibujos, trazos o grafismos) "
                    f"en la sesión «{t_clean}», compartiendo el significado de su creación{proy_ref}."
                ),
                "des": (
                    f"Escribe por propia iniciativa y a su manera ({edad}) utilizando trazos, grafismos o dibujos para comunicar ideas "
                    f"y vivencias durante «{t_clean}», dictando a la docente lo que desea transmitir."
                ),
                "crit": [
                    f"Propone ideas de forma oral para la creación colectiva o individual en «{t_clean}».",
                    "Utiliza dibujos, trazos o grafismos espontáneos según su nivel de escritura.",
                    "Comenta a la docente y compañeros qué quiso comunicar en su producción.",
                ],
                "evid": f"Producción gráfica/escrita espontánea y texto dictado a la docente durante «{t_clean}».",
                "mot": (
                    f"Un títere amigo visita el aula pidiendo ayuda a los niños y niñas para crear juntos «{t_clean}», "
                    "mostrando tarjetas ilustradas disparadoras de ideas."
                ),
                "act": (
                    f"1) Planificación: En asamblea elegimos ¿Qué vamos a crear en «{t_clean}»?, ¿Para quién? y ¿Qué queremos decir? "
                    f"2) Textualización: Los niños dictan sus ideas a la docente en un papelote grande mientras cada uno elabora su escena con dibujos y grafismos propios. "
                    f"3) Revisión y publicación: Leemos juntos nuestra creación terminada, la decoramos y la ubicamos en el mural del aula."
                ),
                "rec": [
                    "Títere motivador y tarjetas de secuencias",
                    "Papelotes, plumones gruesos y limpiatipo",
                    "Hojas de colores, crayolas y lápices gruesos",
                    "Mural exhibidor del aula",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas planifiquen y elaboren un mensaje, cartel o tarjeta creativa en «{t_clean}», "
                    f"utilizando sus propios grafismos, letras conocidas y dibujos con un propósito comunicativo{proy_ref}."
                ),
                "des": (
                    f"Desarrolla sus ideas en torno a un tema con la intención de transmitir un mensaje o emoción ({edad}) "
                    f"en «{t_clean}», siguiendo la linealidad y direccionalidad de la escritura a su manera."
                ),
                "crit": [
                    f"Participa en la planificación del texto (destinatario y mensaje) en «{t_clean}».",
                    "Escribe a su manera combinando trazos, letras de su nombre o dibujos.",
                    "Revisa su producción con ayuda de la docente y la decora con creatividad.",
                ],
                "evid": f"Tarjeta, cartel o nota elaborada con escritura espontánea y firma con su nombre en «{t_clean}».",
                "mot": (
                    f"Descubrimos un 'Buzón de Mensajes Especiales' en el aula junto con sobres de colores, sellos y plumones brillantes "
                    f"para motivar la producción de «{t_clean}»."
                ),
                "act": (
                    f"1) Planificación: Completamos en la pizarra nuestro cuadro planificador: ¿A quién le escribiremos?, ¿Para qué? y ¿Qué mensaje pondremos en «{t_clean}»? "
                    f"2) Textualización: Cada niño recibe su plantilla creativa, escribe a su manera apoyándose en carteles con letras/vocales del aula y firma con su nombre. "
                    f"3) Revisión y envío: Comparten lo que escribieron con la docente (quien anota debajo la transcripción) y depositan o exhiben su trabajo."
                ),
                "rec": [
                    "Buzón decorado y sobres de colores",
                    "Cuadro planificador en papelote",
                    "Tarjetas con letras móviles y carteles de nombres",
                    "Cartulinas, plumones, crayolas y sellos infantiles",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas creen colectivamente una historia o texto ilustrado en «{t_clean}», "
                    f"dictando sus ideas a la docente y plasmando sus propios trazos y dibujos{proy_ref}."
                ),
                "des": (
                    f"Adecúa el texto a la situación comunicativa considerando el propósito ({edad}) al participar en la creación "
                    f"de «{t_clean}» mediante el dictado al adulto y la escritura espontánea."
                ),
                "crit": [
                    f"Aporta ideas coherentes con el tema durante la creación de «{t_clean}».",
                    "Realiza trazos, grafías o dibujos para representar su parte del texto.",
                    "Participa en la lectura final y revisión del texto creado en grupo.",
                ],
                "evid": f"Libro o mural colectivo ilustrado y escrito por los niños sobre «{t_clean}».",
                "mot": (
                    f"Sacamos el 'Cubo Cuentacuentos' con imágenes de personajes, lugares y objetos mágicos para inspirar "
                    f"nuestra creación literaria en «{t_clean}»."
                ),
                "act": (
                    f"1) Planificación con dados: Lanzamos el cubo ilustrado y acordamos los elementos que incluiremos en «{t_clean}». "
                    f"2) Escritura compartida e individual: Los niños dictan la secuencia a la docente en el papelote y luego cada uno diseña su página con dibujos y grafismos propios. "
                    f"3) Edición y presentación: Unimos las páginas formando nuestro libro/mural del aula y lo leemos con orgullo frente a todos."
                ),
                "rec": [
                    "Cubo cuentacuentos con imágenes en cada cara",
                    "Papelotes, plumones y cinta decorativa",
                    "Hojas bond, lápices triangulares y acuarelas",
                    "Tapas de cartulina para encuadernar el libro del aula",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas exploren las letras, vocales o palabras significativas de su entorno "
                    f"y las reproduzcan lúdicamente con trazos, modelado y escritura espontánea en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Escribe a partir de sus hipótesis de escritura ({edad}) explorando la forma y direccionalidad de trazos "
                    f"y letras conocidas durante la sesión «{t_clean}»."
                ),
                "crit": [
                    f"Explora la forma y el trazo de letras o palabras significativas en «{t_clean}».",
                    "Escribe a su manera utilizando diversos soportes (bandejas sensoriales, pizarra, papel).",
                    "Explica con entusiasmo qué escribió o dibujó en su producción.",
                ],
                "evid": f"Trazos sensoriales en bandejas, armado con letras móviles y ficha de escritura espontánea de «{t_clean}».",
                "mot": (
                    f"Presentamos la 'Maleta de las Letras Traviesas' con letras grandes en relieve, arena mágica y tarjetas ilustradas "
                    f"para jugar en «{t_clean}»."
                ),
                "act": (
                    f"1) Vivenciación del trazo: Recorremos con nuestro cuerpo y con carritos de juguete caminos de letras/trazos gigantes dibujados en el piso. "
                    f"2) Exploración multisensorial: Practicamos trazos en bandejas con sémola o harina, armamos palabras con letras móviles y escribimos a nuestra manera en «{t_clean}». "
                    f"3) Socialización: Decoramos nuestra producción con bolitas de papel crepé y la mostramos a nuestros amigos."
                ),
                "rec": [
                    "Maleta con letras en relieve y tarjetas léxicas",
                    "Bandejas sensoriales con sémola o arena de colores",
                    "Letras móviles, hojas bond, papel crepé y goma",
                    "Crayolas y plumones gruesos",
                ],
            },
        ]
    elif comp_id == "com_arte":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas disfruten, exploren diversos lenguajes artísticos (música, danza o plástica) "
                    f"y expresen sus emociones libremente a través de «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Explora por iniciativa propia diversos materiales, sonidos y movimientos ({edad}) en «{t_clean}», "
                    "representando sus vivencias con alegría y socializando lo que realizó."
                ),
                "crit": [
                    f"Explora libremente ritmos, movimientos o materiales artísticos durante «{t_clean}».",
                    "Expresa sus emociones y creatividad con espontaneidad y disfrute.",
                    "Comparte y valora su participación y la de sus compañeros.",
                ],
                "evid": f"Expresión artística vivencial (danza, canto o producción plástica) realizada en «{t_clean}».",
                "mot": (
                    f"La docente ambienta el aula con música festiva y muestra un cofre con pañuelos, instrumentos o materiales de colores "
                    f"para invitar a los niños a vivir la experiencia «{t_clean}»."
                ),
                "act": (
                    f"1) Exploración sensorial: Escuchamos melodías o manipulamos libremente los elementos artísticos sintiendo ritmos, texturas y colores. "
                    f"2) Expresión creativa: Desarrollamos con alegría y libertad «{t_clean}», acompañando los movimientos o creaciones en grupo e integrando a todos. "
                    f"3) Socialización: Presentamos con orgullo lo vivido en un pequeño círculo festivo y nos brindamos un fuerte aplauso."
                ),
                "rec": [
                    "Equipo de sonido y pistas musicales seleccionadas",
                    "Pañuelos de colores, cintas o instrumentos rítmicos",
                    "Materiales gráfico-plásticos variados",
                    "Espacio amplio y despejado del aula",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas experimenten con técnicas gráfico-plásticas, colores y texturas "
                    f"para crear una obra artística original durante «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Transforma diversos materiales del entorno mediante el dibujo, la pintura, el collage o el modelado ({edad}) "
                    f"en «{t_clean}», comentando espontáneamente cómo elaboró su creación."
                ),
                "crit": [
                    f"Experimenta combinando colores, texturas y materiales durante «{t_clean}».",
                    "Aplica su imaginación para diseñar y decorar su proyecto artístico.",
                    "Explica a sus compañeros qué materiales usó y qué representa su obra.",
                ],
                "evid": f"Creación plástica (pintura, collage o modelado) exhibida en la galería artística de «{t_clean}».",
                "mot": (
                    f"Nos colocamos nuestros mandiles de 'Pequeños Grandes Artistas' y descubrimos una paleta gigante con esponjas, "
                    f"témperas y elementos naturales para crear en «{t_clean}»."
                ),
                "act": (
                    f"1) Asamblea y exploración: Observamos los materiales en las mesas, sentimos sus texturas y acordamos cuidarlos y compartirlos. "
                    f"2) Creación artística: Cada niño elige cómo combinar pinturas, esponjas, papeles de colores o arcilla para dar vida a «{t_clean}» al compás de música instrumental suave. "
                    f"3) Galería de arte: Colocamos nuestras obras en el cordel artístico del salón y recorremos la exposición felicitando el talento de cada amigo."
                ),
                "rec": [
                    "Mandiles infantiles y paleta gigante decorativa",
                    "Témperas, esponjas, hisopos, pinceles y rodillos",
                    "Cartulinas, papeles de texturas y goma",
                    "Cordel y ganchitos para la galería de arte",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas se expresen mediante la música, el canto, el ritmo y la danza creativa "
                    f"participando con entusiasmo en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Explora los elementos básicos del sonido, el ritmo y el movimiento corporal ({edad}) "
                    f"durante «{t_clean}», integrándose con alegría en las expresiones musicales del grupo."
                ),
                "crit": [
                    f"Sigue el pulso y el ritmo con su cuerpo o instrumentos de percusión en «{t_clean}».",
                    "Participa con alegría en las coreografías, rondas o canciones propuestas.",
                    "Disfruta del trabajo colectivo respetando el espacio de sus compañeros.",
                ],
                "evid": f"Presentación musical/coreográfica grupal y dibujo rítmico de su experiencia en «{t_clean}».",
                "mot": (
                    f"Escuchamos el sonido sorpresa de un cajón peruano, maracas y panderetas detrás de una cortina decorada, "
                    f"invitando a descubrir la fiesta musical de «{t_clean}»."
                ),
                "act": (
                    f"1) Despertar rítmico: Exploramos sonidos con nuestro propio cuerpo (palmas, zapateo, chasquidos) y luego con instrumentos del sector de música. "
                    f"2) Fiesta creativa: Bailamos y cantamos juntos desarrollando «{t_clean}» con cintas, sombreros o pañuelos, creando pasos propuestos por los mismos niños. "
                    f"3) Relajación y dibujo: Respiramos suavemente, comentamos cómo nos sentimos al bailar/cantar y dibujamos el momento más alegre."
                ),
                "rec": [
                    "Cajón, maracas, toc-toc, panderetas y cascabeles",
                    "Cintas de colores, pañuelos y accesorios festivos",
                    "Parlante con música tradicional e infantil",
                    "Hojas bond y crayolas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas representen historias y personajes mediante el juego dramático y simbólico "
                    f"durante la sesión «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Representa sus ideas y vivencias a través del juego simbólico, títeres o dramatización ({edad}) "
                    f"en «{t_clean}», compartiendo espontáneamente su creación con el grupo."
                ),
                "crit": [
                    f"Asume roles y utiliza gestos, voces o accesorios para dramatizar en «{t_clean}».",
                    "Crea o decora elementos escénicos sencillos (máscaras, títeres o murales).",
                    "Aplaude y valora con respeto la presentación de sus compañeros.",
                ],
                "evid": f"Juego dramático/teatral con accesorios elaborados por los niños en «{t_clean}».",
                "mot": (
                    f"Se abre el 'Baúl de la Fantasía' con sombreros, capas, máscaras y títeres de guante para transformar "
                    f"nuestra aula en el escenario de «{t_clean}»."
                ),
                "act": (
                    f"1) Preparación creativa: Cada niño decora su propio accesorio, corona, máscara o títere de paleta para participar en «{t_clean}». "
                    f"2) Puesta en escena: En pequeños grupos dramatizan y juegan libremente con sus personajes al ritmo de efectos musicales. "
                    f"3) Círculo de aplausos: Comentamos qué personaje nos gustó representar y cómo nos sentimos trabajando en equipo."
                ),
                "rec": [
                    "Baúl de disfraces, telas, sombreros y títeres",
                    "Plantillas de máscaras o títeres de bajalenguas",
                    "Lentejuelas, crayolas, goma y lanas",
                    "Escenario o teatrino del aula",
                ],
            },
        ]
    elif comp_id in ("ps_convive", "ps_identidad"):
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas fortalezcan la convivencia respetuosa, la empatía, la valoración personal y la inclusión "
                    f"participando activamente en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Interactúa de manera respetuosa y solidaria con sus compañeros y adultos ({edad}) durante «{t_clean}», "
                    "reconociendo que todos somos valiosos y practicando acuerdos de buen trato."
                ),
                "crit": [
                    f"Participa con respeto, empatía y buen trato hacia todos sus compañeros en «{t_clean}».",
                    "Expresa sus emociones, gustos o ideas valorando las diferencias de los demás.",
                    "Cumple los acuerdos de convivencia establecidos en el aula.",
                ],
                "evid": f"Participación en dinámicas integradoras, compromisos de buen trato y dibujo alusivo a «{t_clean}».",
                "mot": (
                    f"La docente presenta una dramatización breve con dos títeres o una imagen significativa vinculada a «{t_clean}», "
                    "invitando a conversar sobre cómo nos sentimos cuando compartimos e incluimos a todos."
                ),
                "act": (
                    f"1) Vivencia y problematización: Conversamos a partir de la historia observada sobre «{t_clean}» e identificamos acciones positivas de respeto y colaboración. "
                    f"2) Dinámica vivencial: Realizamos una actividad cooperativa en parejas y equipos donde todos colaboran, se ayudan mutuamente y celebran sus cualidades únicas. "
                    f"3) Compromiso grupal: Elaboramos juntos un cartel o mural con nuestras huellas y dibujos asumiendo compromisos de amistad e inclusión."
                ),
                "rec": [
                    "Títeres, video corto o láminas sobre convivencia e inclusión",
                    "Espejo o tarjetas de emociones",
                    "Papelotes, témperas para huellas y crayolas",
                    "Música alegre de integración",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas reconozcan sus cualidades únicas, expresen sus emociones con seguridad "
                    f"y celebren la alegría de compartir en comunidad a través de «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Se reconoce como miembro importante de su aula y familia ({edad}), expresando sus emociones, gustos "
                    f"y practicando hábitos de cuidado y buen trato durante «{t_clean}»."
                ),
                "crit": [
                    f"Reconoce y expresa sus cualidades, gustos o emociones durante «{t_clean}».",
                    "Muestra actitudes de cariño, inclusión y ayuda mutua con sus amigos.",
                    "Propone o practica acciones sencillas para el bienestar del aula.",
                ],
                "evid": f"Rueda de cualidades/emociones y creación del 'Árbol o Mural de la Amistad' sobre «{t_clean}».",
                "mot": (
                    f"Pasamos por las manos la 'Caja del Tesoro Más Valioso' (que tiene un espejo en el fondo): cada niño mira dentro "
                    f"y descubre quién es ese tesoro especial antes de iniciar «{t_clean}»."
                ),
                "act": (
                    f"1) Rueda del corazón: En círculo compartimos qué nos hace únicos y qué nos gusta hacer junto a nuestros amigos en relación con «{t_clean}». "
                    f"2) Juego cooperativo 'Todos en el mismo barco': Superamos retos lúdicos en equipo donde nadie se queda atrás y todos nos damos palabras de aliento. "
                    f"3) Creación simbólica: Decoramos corazones o siluetas con nuestro nombre y dibujo para armar el mural integrador del salón."
                ),
                "rec": [
                    "Caja sorpresa con espejo interior",
                    "Siluetas de corazones o manos de cartulina",
                    "Fotografías o dibujos de los niños, goma y colores",
                    "Canción sobre la amistad y el buen trato",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas propongan acuerdos de convivencia, practiquen el cuidado de los espacios comunes "
                    f"y participen con alegría y autonomía en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Participa en la construcción colectiva de acuerdos y normas basadas en el respeto y el bienestar de todos ({edad}) "
                    f"al desarrollar la experiencia «{t_clean}»."
                ),
                "crit": [
                    f"Propone ideas y acuerdos para convivir en armonía durante «{t_clean}».",
                    "Colabora en el cuidado de los materiales y espacios compartidos del jardín.",
                    "Expresa cómo se siente al trabajar unido con sus compañeros.",
                ],
                "evid": f"Asamblea democrática infantil y cartel ilustrado de acuerdos sobre «{t_clean}».",
                "mot": (
                    f"Observamos imágenes gigantes de situaciones cotidianas del jardín con lupas de colores (acciones que alegran "
                    f"y acciones por mejorar) vinculadas a «{t_clean}»."
                ),
                "act": (
                    f"1) Análisis en asamblea: Dialogamos sobre las láminas observadas: ¿Qué pasa en esta imagen?, ¿Cómo podemos ayudarnos todos en «{t_clean}»? "
                    f"2) Acción solidaria: Nos organizamos en pequeñas brigadas de amigos para Vivenciar «{t_clean}» practicando el saludo afectuoso, la espera de turnos y el trabajo colaborativo. "
                    f"3) Firma de acuerdos: Pintamos nuestras manitos con témpera alrededor del cartel de acuerdos y dibujamos nuestra experiencia."
                ),
                "rec": [
                    "Láminas grandes de situaciones de convivencia",
                    "Medallas o distintivos de 'Brigada del Buen Trato'",
                    "Papelotes, témperas lavables y toallitas húmedas",
                    "Hojas bond y crayolas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas valoren sus costumbres, tradiciones, hábitos saludables y el sentido de pertenencia "
                    f"a su familia y escuela participando en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Se interesa por conocer y compartir costumbres, celebraciones y prácticas de bienestar ({edad}) "
                    f"junto a sus compañeros durante la sesión «{t_clean}»."
                ),
                "crit": [
                    f"Comparte con entusiasmo sus vivencias familiares o escolares sobre «{t_clean}».",
                    "Respeta y valora las ideas, costumbres y aportes de sus compañeros.",
                    "Demuestra autonomía y alegría en las actividades colectivas.",
                ],
                "evid": f"Compartir vivencial en aula y collage grupal conmemorativo de «{t_clean}».",
                "mot": (
                    f"Abrimos el 'Álbum Viajero de Nuestro Jardín' con fotografías, objetos o recuerdos significativos "
                    f"que dan pie a conversar sobre «{t_clean}»."
                ),
                "act": (
                    f"1) Diálogo de saberes: Cada niño comenta lo que observa en el álbum y comparte qué significa para él o su familia «{t_clean}». "
                    f"2) Actividad integradora: Realizamos una dinámica festiva y colaborativa en equipos preparando detalles o dinámicas alusivas a «{t_clean}». "
                    f"3) Cierre afectivo: Nos damos un abrazo grupal, colocamos nuestros trabajos en el panel principal y reflexionamos sobre lo lindo que es aprender juntos."
                ),
                "rec": [
                    "Álbum ilustrado o mural de fotografías",
                    "Banderines, cartulinas de colores y papeles decorativos",
                    "Equipo de sonido con música alegre",
                    "Crayolas, plumones y goma",
                ],
            },
        ]
    elif comp_id == "psico_motricidad":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas se desenvuelvan con autonomía explorando las posibilidades de movimiento de su cuerpo, "
                    f"coordinación y equilibrio durante «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Realiza acciones y juegos motrices de manera autónoma ({edad}) regulando su velocidad, fuerza y equilibrio "
                    f"al participar en «{t_clean}» y expresando corporalmente sus emociones."
                ),
                "crit": [
                    f"Coordina sus movimientos corporales con seguridad y autonomía en «{t_clean}».",
                    "Respeta el espacio propio y el de sus compañeros durante el juego motriz.",
                    "Representa gráficamente la experiencia corporal vivida.",
                ],
                "evid": f"Desenvolvimiento corporal en el circuito/juego motriz y dibujo de su experiencia en «{t_clean}».",
                "mot": (
                    f"En asamblea en la sala o patio, calentamos nuestro cuerpo con una canción rítmica y descubrimos los materiales motrices preparados para «{t_clean}»."
                ),
                "act": (
                    f"1) Expresividad motriz: Los niños exploran libremente y luego participan en los retos motrices de «{t_clean}» (saltar, girar, desplazarse a distintos ritmos). "
                    f"2) Relajación: Recostados sobre petates o alfombras escuchamos música suave respirando profundamente como globos que se inflan y desinflan. "
                    f"3) Expresión gráfico-plástica: Dibujan en hojas el momento que más disfrutaron moverse."
                ),
                "rec": [
                    "Aros, conos, cintas y pelotas suaves",
                    "Equipo de sonido con música rítmica y melodía de relajación",
                    "Petates o colchonetas",
                    "Hojas bond y crayolas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas afiancen su coordinación motora gruesa y fina, orientación espacial y control postural "
                    f"a través del circuito de aventuras «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Coordina movimientos para desplazarse con seguridad y utiliza objetos con precisión ({edad}) "
                    f"orientándose en el espacio y el tiempo durante «{t_clean}»."
                ),
                "crit": [
                    f"Supera con autonomía los desafíos de equilibrio y coordinación en «{t_clean}».",
                    "Regula su fuerza y velocidad cuidando su cuerpo y el de sus amigos.",
                    "Verbaliza y dibuja las acciones motrices que realizó.",
                ],
                "evid": f"Participación en el circuito motor y modelado/dibujo de su cuerpo en movimiento durante «{t_clean}».",
                "mot": (
                    f"La docente presenta una 'Cinta Mágica del Movimiento' y una pandereta: cuando suena rápido nos movemos como conejitos "
                    f"y cuando suena lento caminamos como tortugas, preparándonos para «{t_clean}»."
                ),
                "act": (
                    f"1) Juego y circuito motor: Recorremos estaciones con caminos de equilibrio, salto en aros, lanzamiento de pelotas de trapo y reptado en colchonetas para vivenciar «{t_clean}». "
                    f"2) Vuelta a la calma: Sentados en círculo hacemos el juego de la 'Plumita viajera' soplando suavemente y sintiendo los latidos de nuestro corazón. "
                    f"3) Representación: Modelan con plastilina o dibujan con plumones la estación del circuito que más les gustó."
                ),
                "rec": [
                    "Colchonetas, vigas o cintas de equilibrio y aros",
                    "Pelotas de trapo y cestas de colores",
                    "Pandereta y música instrumental de relajación",
                    "Plastilina, hojas bond y plumones",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas expresen corporalmente sus sensaciones, ritmos y emociones mediante juegos motores "
                    f"cooperativos en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Expresa corporalmente sus sensaciones y emociones a través del tono, gesto, postura, ritmo y movimiento ({edad}) "
                    f"en situaciones lúdicas de «{t_clean}»."
                ),
                "crit": [
                    f"Se desplaza con soltura adaptando sus movimientos al ritmo y las consignas de «{t_clean}».",
                    "Disfruta del juego motor cooperativo respetando los acuerdos de seguridad.",
                    "Plasma mediante el dibujo la vivencia corporal realizada.",
                ],
                "evid": f"Juegos cooperativos con paracaídas/telas y representación gráfica de «{t_clean}».",
                "mot": (
                    f"Desplegamos en el patio una gran tela multicolor (o paracaídas lúdico) que sube y baja haciendo olas "
                    f"para invitar a todos a jugar en «{t_clean}»."
                ),
                "act": (
                    f"1) Vivencia corporal con telas y ritmos: Jugamos a hacer olas suaves y fuertes, cambiar de lugar por debajo de la tela y mantener pelotas livianas en movimiento durante «{t_clean}». "
                    f"2) Relajación sensorial: Nos recostamos sobre la tela multicolor cerrando los ojos mientras escuchamos sonidos de la naturaleza. "
                    f"3) Plasmar lo vivido: En el aula dibujamos con crayolas y témperas cómo se movió nuestro cuerpo con nuestros amigos."
                ),
                "rec": [
                    "Tela grande multicolor o paracaídas lúdico",
                    "Pelotas plásticas livianas y globos",
                    "Parlante con música dinámica y sonidos de la naturaleza",
                    "Hojas bond, crayolas y témperas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas descubran su predominio lateral, equilibrio postural y precisión óculo-manual "
                    f"y óculo-podal jugando en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Explora y descubre su lado dominante y sus posibilidades de movimiento por propia iniciativa ({edad}) "
                    f"al realizar desafíos motrices en «{t_clean}»."
                ),
                "crit": [
                    f"Realiza lanzamientos, saltos o desplazamientos con coordinación en «{t_clean}».",
                    "Demuestra autonomía, confianza y alegría al explorar nuevos movimientos.",
                    "Comenta qué parte de su cuerpo utilizó más durante la actividad.",
                ],
                "evid": f"Participación en estación de puntería/equilibrio y dibujo libre sobre «{t_clean}».",
                "mot": (
                    f"Iniciamos con el 'Cuento Motor de la Selva/Aventura', imitando el vuelo de las aves, el salto de las ranas "
                    f"y el paso firme de los elefantes rumbo a «{t_clean}»."
                ),
                "act": (
                    f"1) Acción motriz: Participamos en juegos de puntería, túneles de gateo, caminos en zigzag y saltos con ambos pies desarrollando «{t_clean}». "
                    f"2) Respiración y calma: Realizamos estiramientos suaves acompañados de una canción de cuna instrumental. "
                    f"3) Expresión gráfica: Dibujamos en nuestras hojas cómo logramos superar cada reto motriz."
                ),
                "rec": [
                    "Túnel de gateo, conos, sogas y bolos infantiles",
                    "Bolsitas de semillas o pelotas pequeñas",
                    "Música para cuento motor y relajación",
                    "Hojas de dibujo y colores",
                ],
            },
        ]
    elif comp_id == "cyt_indaga":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas exploren con curiosidad, formulen preguntas e hipótesis y descubran hechos "
                    f"de su entorno natural o físico mediante la indagación «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Hace preguntas que expresan su curiosidad sobre objetos, seres vivos o fenómenos ({edad}) y obtiene información "
                    f"al observar, manipular y experimentar durante «{t_clean}»."
                ),
                "crit": [
                    f"Formula preguntas e hipótesis sencillas antes de experimentar en «{t_clean}».",
                    "Observa y manipula materiales registrando los cambios o características que descubre.",
                    "Comunica de forma oral y gráfica los resultados de su indagación.",
                ],
                "evid": f"Experimento/exploración vivencial y ficha de registro científico infantil sobre «{t_clean}».",
                "mot": (
                    f"La docente se coloca una bata y lentes de 'Científica Curiosa' y presenta una bandeja de laboratorio con lupas "
                    f"y elementos sorpresa para investigar «{t_clean}»."
                ),
                "act": (
                    f"1) Problematización e hipótesis: Observamos los elementos de «{t_clean}» y preguntamos ¿Qué pasará si...?, anotando en un papelote las predicciones de los niños. "
                    f"2) Experimentación y registro: En equipos usan lupas, envases y materiales seguros para experimentar paso a paso y observar qué ocurre. "
                    f"3) Conclusión y comunicación: Comparamos lo que ocurrió con nuestras hipótesis iniciales y dibujamos el antes y después de nuestro descubrimiento."
                ),
                "rec": [
                    "Lupas infantiles, bandejas y envases transparentes",
                    "Elementos naturales o materiales de experimentación seguros",
                    "Papelote de hipótesis y conclusiones",
                    "Hojas de registro científico, lápices y colores",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas observen, comparen y describan características de los elementos o seres vivos "
                    f"participando como pequeños investigadores en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Obtiene información sobre las características de los objetos y materiales que explora a través de sus sentidos ({edad}) "
                    f"en «{t_clean}», comunicando lo que aprendió."
                ),
                "crit": [
                    f"Utiliza sus sentidos e instrumentos sencillos (lupas, goteros) para explorar en «{t_clean}».",
                    "Compara semejanzas, diferencias o transformaciones en lo observado.",
                    "Dibuja y explica con sus propias palabras el proceso de su descubrimiento.",
                ],
                "evid": f"Mesa de exploración sensorial/científica y cuaderno de campo ilustrado sobre «{t_clean}».",
                "mot": (
                    f"Llega al salón el 'Maletín del Explorador de la Naturaleza' con binoculares de cartón, lupas y una carta misteriosa "
                    f"que nos invita a investigar «{t_clean}»."
                ),
                "act": (
                    f"1) Pregunta investigable: Dialogamos en asamblea ¿Qué queremos descubrir hoy sobre «{t_clean}»? y proponemos cómo averiguarlo. "
                    f"2) Búsqueda de información: Exploramos directamente las muestras en nuestras mesas sensoriales tocando, oliendo y observando con lupas. "
                    f"3) Socialización de hallazgos: Registramos mediante dibujos nuestros hallazgos y compartimos en plenaria qué nos sorprendió más."
                ),
                "rec": [
                    "Maletín de explorador, binoculares y lupas",
                    "Muestras reales para observación sensorial",
                    "Cuadro comparativo en papelote",
                    "Hojas bond, crayolas y plastilina",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas comprueben sus ideas mediante la experimentación práctica y el cuidado del entorno "
                    f"durante la actividad «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Compara aspectos del objeto o fenómeno para comprobar su respuesta y expresa en forma oral o gráfica ({edad}) "
                    f"lo que hizo y aprendió en «{t_clean}»."
                ),
                "crit": [
                    f"Propone posibles respuestas ante la pregunta retadora de «{t_clean}».",
                    "Sigue los pasos de la experiencia científica cuidando los materiales.",
                    "Explica qué descubrió al finalizar la experiencia.",
                ],
                "evid": f"Demostración práctica en equipo y mural de conclusiones gráficas sobre «{t_clean}».",
                "mot": (
                    f"Presentamos una 'Caja Sensorial con Orificios' donde los niños introducen la mano para adivinar texturas y formas "
                    f"vinculadas al tema de «{t_clean}»."
                ),
                "act": (
                    f"1) Formulación de hipótesis: Anotamos qué creemos que hay y qué sucederá en la experiencia de «{t_clean}». "
                    f"2) Acción experimental: Manipulamos los insumos en equipos (mezclas, germinación, flotación o clasificación natural) observando atentamente cada cambio. "
                    f"3) Evaluación y dibujo: Conversamos sobre si nuestras predicciones se cumplieron y plasmamos el resultado en una ficha ilustrada."
                ),
                "rec": [
                    "Caja sensorial decorada",
                    "Recipientes, goteros, cucharas medidoras e insumos del experimento",
                    "Papelote y plumones gruesos",
                    "Hojas de aplicación y colores",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas indaguen con asombro cómo funcionan o cambian los elementos de su ambiente "
                    f"a través del taller científico «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Propone acciones y el uso de materiales sencillos para buscar información ({edad}) sobre «{t_clean}», "
                    "compartiendo sus registros con sus compañeros."
                ),
                "crit": [
                    f"Participa activamente proponiendo ideas para explorar en «{t_clean}».",
                    "Registra con dibujos o marcas la información obtenida.",
                    "Muestra respeto y cuidado por la naturaleza y los materiales del aula.",
                ],
                "evid": f"Registro gráfico de observación paso a paso y exposición oral sobre «{t_clean}».",
                "mot": (
                    f"Un títere 'Profesor Chiflado' intenta resolver un misterio curioso frente a los niños y les pide convertirse "
                    f"en detectives científicos para «{t_clean}»."
                ),
                "act": _build_procesos_didacticos_desarrollo(t_clean, comp_id, variant=3),
                "rec": [
                    "Títere científico y sellos motivadores",
                    "Materiales concretos de indagación por mesa",
                    "Cartulinas, crayolas y plumones",
                    "Mandiles o credenciales de investigadores",
                ],
            },
        ]
    elif comp_id == "ps_religion":
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas reconozcan el amor de Dios, la bondad y el respeto al prójimo "
                    f"a través de la experiencia «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Expresa por propia iniciativa el amor y cuidado que recibe de su entorno ({edad}) "
                    f"y participa en gestos de solidaridad y gratitud durante «{t_clean}»."
                ),
                "crit": [
                    f"Escucha con atención el relato bíblico y comprende su mensaje principal en «{t_clean}».",
                    "Expresa con dibujos, canto u oración lo que siente y aprendió.",
                    "Propone y practica acciones de amor, ayuda y respeto con sus compañeros.",
                ],
                "evid": f"Dibujo o trabajo manual sobre la enseñanza de «{t_clean}» y compromiso oral de buen trato.",
                "mot": (
                    f"La docente presenta una 'Caja del Amor' con láminas y un corazón dorado para introducir "
                    f"con dulzura el tema «{t_clean}»."
                ),
                "act": _build_procesos_didacticos_desarrollo(t_clean, comp_id, variant=0),
                "rec": [
                    "Biblia infantil o láminas ilustradas",
                    "Caja decorada y corazón dorado",
                    "Hojas bond, crayolas y papel de colores",
                    "Cancionero o audio suave",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas descubran valores de gratitud, solidaridad y cuidado de la creación "
                    f"participando en «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Demuestra su amor al prójimo acogiendo y compartiendo con todos ({edad}) "
                    f"durante la experiencia «{t_clean}»."
                ),
                "crit": [
                    f"Participa con respeto en la escucha y diálogo sobre «{t_clean}».",
                    "Reconoce valores como compartir, ayudar y agradecer.",
                    "Representa gráficamente la enseñanza vivida hoy.",
                ],
                "evid": f"Ficha gráfica creativa y expresión oral de gratitud sobre «{t_clean}».",
                "mot": (
                    f"Entonamos una canción de agradecimiento y observamos fotografías de niños ayudándose "
                    f"mutuamente para presentar «{t_clean}»."
                ),
                "act": _build_procesos_didacticos_desarrollo(t_clean, comp_id, variant=1),
                "rec": [
                    "Fotografías o tarjetas de valores",
                    "Láminas del relato bíblico",
                    "Plastilina, crayolas y stickers",
                    "Equipo de sonido",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas reflexionen sobre el cariño, el perdón y la convivencia armoniosa "
                    f"a partir del relato de «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Participa en momentos de oración, canto y diálogo sobre valores cristianos ({edad}) "
                    f"vinculados a «{t_clean}»."
                ),
                "crit": [
                    f"Identifica actitudes positivas en el relato trabajado en «{t_clean}».",
                    "Se expresa con cariño y respeto hacia sus compañeros.",
                    "Asume un compromiso sencillo para practicar en casa.",
                ],
                "evid": f"Tarjeta de compromiso de valores decorada y participación en la oración sobre «{t_clean}».",
                "mot": (
                    f"Un títere amable llega al salón contando una situación de amistad y pide escuchar juntos "
                    f"la enseñanza de «{t_clean}»."
                ),
                "act": _build_procesos_didacticos_desarrollo(t_clean, comp_id, variant=2),
                "rec": [
                    "Títere y láminas ilustradas",
                    "Cartulinas pequeñas para tarjetas",
                    "Plumones, colores y goma",
                    "Mural de los valores",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas vivencien valores de amor y cuidado hacia las personas y la naturaleza "
                    f"durante «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Reconoce y agradece con espontaneidad lo bueno de su familia, amigos y entorno ({edad}) "
                    f"al participar en «{t_clean}»."
                ),
                "crit": [
                    f"Escucha con respeto el relato bíblico adaptado sobre «{t_clean}».",
                    "Comunica con sus palabras cómo practicará el valor aprendido.",
                    "Crea una expresión gráfica alusiva al mensaje.",
                ],
                "evid": f"Creación gráfica simbólica y registro grupal de acciones de amor en «{t_clean}».",
                "mot": (
                    f"Presentamos elementos de la naturaleza y láminas alegres para agradecer y motivar "
                    f"el encuentro con «{t_clean}»."
                ),
                "act": _build_procesos_didacticos_desarrollo(t_clean, comp_id, variant=3),
                "rec": [
                    "Elementos naturales y láminas a color",
                    "Papelote y plumones gruesos",
                    "Hojas de aplicación y crayolas",
                    "Audio musical instrumental",
                ],
            },
        ]
    else:
        # com_oral / General
        variants = [
            {
                "prop": (
                    f"Que los niños y las niñas expresen espontáneamente sus ideas, saberes y experiencias sobre «{t_clean}», "
                    f"dialogando en asamblea y escuchando con atención a sus compañeros{proy_ref}."
                ),
                "des": (
                    f"Expresa sus ideas, emociones y vivencias utilizando palabras de uso frecuente, gestos y movimientos ({edad}) "
                    f"al interactuar con sus pares y la docente durante «{t_clean}»."
                ),
                "crit": [
                    f"Expresa oralmente sus ideas y experiencias relacionadas con «{t_clean}».",
                    "Escucha con atención a sus compañeros esperando su turno para hablar.",
                    "Participa activamente en los juegos verbales o diálogos propuestos.",
                ],
                "evid": f"Participación oral en asamblea, juegos verbales (palmadas/diálogos) y dibujo sobre «{t_clean}».",
                "mot": (
                    f"La docente muestra una 'caja sorpresa' con imágenes, tarjetas y objetos reales alusivos a «{t_clean}», "
                    "invitando a descubrirlos uno por uno mediante adivinanzas o palmadas rítmicas."
                ),
                "act": (
                    f"1) Antes del diálogo/juego oral: Nos ubicamos en semicírculo, recordamos nuestros acuerdos de escucha activa y observamos el material de «{t_clean}». "
                    f"2) Durante la actividad: Participamos en dinámicas orales, juegos con imágenes, palmadas o narraciones colectivas sobre «{t_clean}», anotando los aportes de los niños en un organizador visual. "
                    f"3) Después de la actividad: Socializamos lo descubierto y plasmamos mediante el dibujo la parte que más nos entusiasmó."
                ),
                "rec": [
                    "Caja sorpresa decorada",
                    "Tarjetas léxicas e imágenes grandes a color",
                    "Papelote organizador y plumones",
                    "Hojas de aplicación, colores y plastilina",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas participen en conversaciones, rimas o juegos verbales sobre «{t_clean}», "
                    f"utilizando gestos, entonación adecuada y vocabulario cotidiano para comunicar sus propuestas{proy_ref}."
                ),
                "des": (
                    f"Participa en conversaciones o escucha relatos, rimas y adivinanzas ({edad}), formulando preguntas o respondiendo "
                    f"en forma pertinente a lo que le dicen durante «{t_clean}»."
                ),
                "crit": [
                    f"Comunica sus ideas con claridad apoyándose en gestos y movimientos en «{t_clean}».",
                    "Responde y formula preguntas sencillas manteniendo el hilo del tema.",
                    "Disfruta de los juegos de expresión oral respetando la palabra de sus amigos.",
                ],
                "evid": f"Expresión oral con el 'Micrófono Mágico', registro de aportes en papelote y dibujo creativo de «{t_clean}».",
                "mot": (
                    f"Presentamos el 'Micrófono Mágico de la Palabra' y una ruleta de imágenes coloridas que al girar nos invita "
                    f"a conversar y jugar con los sonidos y temas de «{t_clean}»."
                ),
                "act": (
                    f"1) Antes del discurso oral: Nos sentamos en cojines formando una ronda, probamos el micrófono mágico y acordamos escuchar con cariño a quien tiene la palabra. "
                    f"2) Durante el intercambio: Giramos la ruleta de «{t_clean}», comentamos nuestras ideas, jugamos con palmadas silábicas o rimas y construimos un mapa de ideas con dibujos en la pizarra. "
                    f"3) Después del diálogo: Cada niño dibuja su propuesta o palabra favorita y la presenta brevemente a su mesa."
                ),
                "rec": [
                    "Micrófono mágico decorado y ruleta de imágenes",
                    "Cojines para asamblea y pizarra acrílica",
                    "Papelotes, plumones de colores y tarjetas ilustradas",
                    "Hojas bond y crayolas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas narren y compartan sus vivencias, opiniones y propuestas en torno a «{t_clean}», "
                    f"fortaleciendo su seguridad comunicativa y escucha empática{proy_ref}."
                ),
                "des": (
                    f"Desarrolla sus ideas manteniéndose por lo general en el tema y utiliza vocabulario de uso frecuente ({edad}) "
                    f"para interactuar con sus compañeros y docente en «{t_clean}»."
                ),
                "crit": [
                    f"Narra o comenta hechos y propuestas sobre «{t_clean}» con espontaneidad.",
                    "Utiliza recursos no verbales (sonrisas, gestos, ademanes) al expresarse.",
                    "Opina sobre lo que más le gustó de las ideas compartidas en el aula.",
                ],
                "evid": f"Mesa redonda infantil, lluvia de ideas en mural y representación gráfica sobre «{t_clean}».",
                "mot": (
                    f"Un 'Peluche Viajero' llega con un bolso lleno de fotografías y tarjetas preguntonas sobre «{t_clean}»; "
                    f"quien recibe el peluche comparte su idea con el grupo."
                ),
                "act": (
                    f"1) Preparación de la asamblea: Recibimos al peluche viajero, observamos las tarjetas disparadoras y abrimos el diálogo sobre «{t_clean}». "
                    f"2) Desarrollo comunicativo: Jugamos a 'La Telaraña de las Ideas' pasando un ovillo de lana de color mientras cada niño expresa su aporte o experiencia sobre «{t_clean}», que la docente registra en el mural. "
                    f"3) Cierre expresivo: Leemos juntos todas las ideas reunidas y elaboramos un dibujo colectivo para recordar lo conversado."
                ),
                "rec": [
                    "Peluche viajero y bolso con tarjetas preguntonas",
                    "Ovillo de lana de color para la dinámica de diálogo",
                    "Papelotes, limpiatipo y plumones gruesos",
                    "Hojas de colores, crayolas y témperas",
                ],
            },
            {
                "prop": (
                    f"Que los niños y las niñas desarrollen su expresión oral y conciencia fonológica jugando con palabras, "
                    f"canciones, adivinanzas y diálogos sobre «{t_clean}»{proy_ref}."
                ),
                "des": (
                    f"Recupera información explícita de un texto oral y se expresa espontáneamente a partir de sus saberes previos ({edad}) "
                    f"durante la experiencia «{t_clean}»."
                ),
                "crit": [
                    f"Identifica sonidos, palabras o mensajes orales trabajados en «{t_clean}».",
                    "Se expresa con pronunciación entendible y entusiasmo frente al grupo.",
                    "Interviene pertinentemente en los diálogos respetando los acuerdos del salón.",
                ],
                "evid": f"Juegos verbales rítmicos, diálogo grupal y ficha ilustrada sobre «{t_clean}».",
                "mot": (
                    f"Se proyecta o muestra un 'Televisor de Cartón Gigante' por donde desfilan láminas animadas y adivinanzas "
                    f"sobre «{t_clean}»."
                ),
                "act": (
                    f"1) Antes de la dinámica oral: Observamos el televisor gigante del aula y despertamos nuestra voz con ejercicios divertidos de soplo y trabalenguas cortos. "
                    f"2) Durante la dinámica: Dialogamos sobre cada escena de «{t_clean}», separamos palabras clave con palmadas y zapateos e inventamos rimas sencillas en equipo. "
                    f"3) Después de la dinámica: Dibujamos y decoramos los elementos de los que hablamos hoy y los exponemos en la pizarra."
                ),
                "rec": [
                    "Televisor didáctico de cartón y rollo de láminas",
                    "Tarjetas de vocabulario e instrumentos de percusión",
                    "Papelote de registro y plumones",
                    "Hojas bond, crayolas y stickers",
                ],
            },
        ]

    selected = variants[v]
    rec = list(selected["rec"])
    ctx_moments = _contextual_moments_for_title(
        titulo=t_clean,
        nombre_proyecto=nombre_proyecto,
        comp_id=comp_id,
        variant=v,
    )
    preg_retadora = _build_pregunta_retadora(t_clean, comp_id, variant=v)
    strict_act = _build_procesos_didacticos_desarrollo(t_clean, comp_id, variant=v)
    cie_enriquecido = (
        f"Socialización y metacognición: {ctx_moments['cie']} "
        "Valoramos las evidencias de los niños y brindamos retroalimentación positiva."
    )

    if taller and taller.strip():
        t_name = taller.strip()
        ctx_taller = _contextual_taller_for_title(t_name, edad=edad, variant=v)
        tal_ini = ctx_taller["inicio"]
        tal_des = ctx_taller["desarrollo"]
        tal_cie = ctx_taller["cierre"]
        tal_txt = ctx_taller["bloque"]
        rec.append(f"Materiales específicos para el taller «{t_name}»")
    else:
        tal_ini = ""
        tal_des = ""
        tal_cie = ""
        tal_txt = ""

    return {
        "prop": selected["prop"],
        "des": selected["des"],
        "crit": list(selected["crit"]),
        "evid": selected["evid"],
        "mot": ctx_moments["mot"],
        "sab": ctx_moments["sab"],
        "preg": preg_retadora,
        "act": strict_act,
        "cie": cie_enriquecido,
        "tal": tal_txt,
        "tal_ini": tal_ini,
        "tal_des": tal_des,
        "tal_cie": tal_cie,
        "rec": rec,
    }


def _assemble_session(
    fields: Dict[str, Any],
    titulo: str,
    fecha: str,
    taller: str,
    chosen_comp: Dict[str, Any],
    fallback_fields: Dict[str, Any],
    variant: int = 0,
) -> Dict[str, Any]:
    """Combina los campos generados por IA con respaldo pedagógico si algún campo vino vacío,
    garantizando el cumplimiento estricto de los procesos didácticos oficiales."""
    v = abs(int(variant or 0)) % 4
    prop = (fields.get("prop") or fallback_fields["prop"]).strip()
    des = (fields.get("des") or fallback_fields["des"]).strip()
    crit_list = [c for c in (fields.get("crit") or []) if c] or fallback_fields["crit"]
    evid = (fields.get("evid") or fallback_fields["evid"]).strip()
    mot = (fields.get("mot") or fallback_fields["mot"]).strip()
    sab = (fields.get("sab") or fallback_fields.get("sab") or "").strip()
    preg = (fields.get("preg") or fallback_fields.get("preg") or _build_pregunta_retadora(titulo, str(chosen_comp["id"]), v)).strip()
    raw_act = (fields.get("act") or "").strip()
    if _validate_uses_procesos_didacticos(raw_act, chosen_comp):
        act = raw_act
    else:
        act = fallback_fields["act"].strip()
    cie = (fields.get("cie") or fallback_fields.get("cie") or "").strip()
    tal_ini = (fields.get("tal_ini") or fallback_fields.get("tal_ini") or "").strip()
    tal_des = (fields.get("tal_des") or fallback_fields.get("tal_des") or "").strip()
    tal_cie = (fields.get("tal_cie") or fallback_fields.get("tal_cie") or "").strip()
    rec_list = [r for r in (fields.get("rec") or []) if r] or fallback_fields["rec"]

    saberes_line = f"Saberes previos:\n{sab}" if sab else (
        "Saberes previos:\n"
        f"La docente dialoga con el grupo preguntando: ¿Qué observamos? ¿Qué sabemos acerca de «{titulo}»? "
        "¿Cómo creen que lo realizaremos hoy? Se registran sus ideas en un papelote."
    )
    cierre_line = cie if cie else (
        f"Socialización y metacognición: En asamblea comentamos lo realizado en «{titulo}»: ¿Qué aprendimos hoy? "
        "¿Cómo lo hicimos? ¿Qué fue lo que más nos gustó? Valoramos las evidencias y brindamos retroalimentación positiva."
    )

    partes_secuencia = [
        "NOS SALUDAMOS CON ALEGRÍA",
        "PARTICIPAMOS EN LAS ACTIVIDADES DIARIAS ESPERANDO MI TURNO",
        (
            "(Asistencia, SS. HH., Oración, Calendario, ¿Cómo está el día hoy?, "
            "Estadística de la asistencia de los niños y niñas, Expresión oral: canciones, "
            "rimas, poesías, juegos verbales y conciencia fonológica)"
        ),
        "",
        "JUEGO COMPARTIENDO LOS MATERIALES (JUEGO LIBRE EN SECTORES):",
        "Organización: Los niños y niñas deciden en qué sector jugar, con quién y cómo organizarse.",
        "Ejecución o Desarrollo: Juegan libremente mientras la docente observa y acompaña con respeto.",
        "Orden: Mediante una canción guardan los materiales en armonía y dejan ordenado cada sector.",
        "Socialización: En asamblea comentan a qué jugaron, cómo lo hicieron y con quiénes compartieron.",
        "Representación y metacognición: Representan mediante dibujo o modelado su experiencia de juego.",
        "",
        "¡ATENCIÓN! ¡ES HORA DE APRENDER ALGO INTERESANTE!",
        f"TÍTULO: {titulo.upper()}",
        "",
        "INICIO:",
        f"Motivación:\n{mot}",
        saberes_line,
        f"Pregunta retadora:\n{preg}",
        f"Propósito de la sesión:\nLa docente comunica con entusiasmo: «Hoy trabajaremos '{titulo}'. {prop}»",
        "DUA: Se emplean apoyos visuales, material concreto y lenguaje gestual para favorecer múltiples formas de comprensión.",
        "",
        "DESARROLLO:",
        act,
        "DUA: Se respetan los ritmos y estilos de aprendizaje permitiendo expresarse de forma oral, gestual, manipulativa o gráfica.",
        "",
        "CIERRE:",
        cierre_line,
        "",
        "COMAMOS ALIMENTOS NUTRITIVOS PARA CRECER SANOS Y FUERTES",
        "JUGAMOS EN EL PATIO RESPETÁNDONOS Y CUIDÁNDONOS",
    ]

    if taller and taller.strip():
        t_clean = taller.strip()
        if not tal_ini or not tal_des or not tal_cie:
            ctx_t = _contextual_taller_for_title(t_clean, edad="4 años", variant=v)
            tal_ini = tal_ini or ctx_t["inicio"]
            tal_des = tal_des or ctx_t["desarrollo"]
            tal_cie = tal_cie or ctx_t["cierre"]
        if not tal_ini.upper().startswith("INICIO:"):
            tal_ini = f"INICIO: {tal_ini}"
        if not tal_des.upper().startswith("DESARROLLO:"):
            tal_des = f"DESARROLLO: {tal_des}"
        if not tal_cie.upper().startswith("CIERRE:"):
            tal_cie = f"CIERRE: {tal_cie}"
        taller_bloque = f"Taller: {t_clean}\n{tal_ini}\n{tal_des}\n{tal_cie}"
        partes_secuencia.extend(
            [
                "",
                f"Taller: {t_clean}",
                tal_ini,
                tal_des,
                tal_cie,
            ]
        )
    else:
        taller_bloque = ""

    partes_secuencia.extend(["", "ACTIVIDADES DE SALIDA"])

    return {
        "fecha": fecha,
        "titulo": titulo,
        "taller": taller,
        "taller_detalle": taller_bloque,
        "competencia_id": str(chosen_comp["id"]),
        "area": str(chosen_comp["area"]),
        "competencia": str(chosen_comp["competencia"]),
        "estandar": str(chosen_comp["estandar"]),
        "capacidades": "\n".join(f"• {cap}" for cap in chosen_comp["capacidades"]),
        "procesos_didacticos": [p.get("paso", "") for p in (chosen_comp.get("procesos_didacticos") or []) if p.get("paso")],
        "proposito": prop,
        "desempeno": des,
        "criterio_evaluacion": "\n".join(f"• {c}" for c in crit_list),
        "evidencias": evid,
        "secuencia_didactica": "\n".join(partes_secuencia),
        "recursos": "\n".join(f"• {r}" for r in rec_list),
        "variant": v,
    }


def _build_plain_tag_prompt(
    titulo: str,
    taller: str,
    edad: str,
    variant: int = 0,
    chosen_comp: Optional[Dict[str, Any]] = None,
) -> str:
    taller_txt = f" | Taller: {taller}" if taller else ""
    var_hint = (
        f" (Propuesta creativa alternativa #{variant + 1}: usa una dinámica, motivación y materiales diferentes)"
        if variant > 0
        else ""
    )
    proc_block = ""
    if chosen_comp:
        pasos = [p.get("paso", "") for p in (chosen_comp.get("procesos_didacticos") or []) if p.get("paso")]
        if pasos:
            pasos_txt = " -> ".join(f"{p}:" for p in pasos)
            proc_block = (
                f"\nPROCESOS DIDÁCTICOS OBLIGATORIOS (NO omitas ni cambies los nombres en ACTIVIDAD:): "
                f"{pasos_txt}\n"
            )
    return (
        f"Sesión Educación Inicial ({edad}): {titulo}{taller_txt}{var_hint}{proc_block}"
        "Empieza directamente con PROPOSITO: y completa cada línea con contenido corto, directo y 100% relacionado con el tema:\n"
        "PROPOSITO:\n"
        "DESEMPENO:\n"
        "CRITERIOS: criterio 1 | criterio 2 | criterio 3\n"
        "EVIDENCIA:\n"
        "MOTIVACION:\n"
        "SABERES:\n"
        "ACTIVIDAD: (desarrolla usando exactamente los procesos didácticos obligatorios)\n"
        "CIERRE: (incluye socialización, metacognición, valoración de evidencias y retroalimentación)\n"
        "TALLER:\n"
        "RECURSOS: material 1, material 2, material 3, material 4"
    )


async def _generate_with_groq(prompt: str, api_key: str, temperature: float = 0.45) -> str:
    model_name = "llama-3.3-70b-versatile"
    async with httpx.AsyncClient(timeout=30.0) as client:
        resp = await client.post(
            GROQ_API_URL,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json={
                "model": model_name,
                "temperature": temperature,
                "max_tokens": 420,
                "messages": [
                    {
                        "role": "system",
                        "content": "Especialista en Educación Inicial MINEDU Perú. Responde solo con las etiquetas pedidas, rico, claro y concreto.",
                    },
                    {"role": "user", "content": prompt},
                ],
            },
        )
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]


async def generate_session_with_ollama(
    titulo: str,
    fecha: str,
    taller: str = "",
    edad: str = "4 años",
    nombre_proyecto: str = "",
    situacion_significativa: str = "",
    competencia_id: Optional[str] = None,
    model: str = "instant:minedu",
    variant: int = 0,
) -> Dict[str, Any]:
    chosen_comp = get_competencia_by_id(competencia_id) or infer_competencia(titulo, taller)
    fallback = _instant_pedagogical_fields(titulo, taller, edad, nombre_proyecto, chosen_comp, variant=variant)

    if not model or model.startswith("instant:"):
        return _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)

    prompt = _build_plain_tag_prompt(titulo, taller, edad, variant=variant, chosen_comp=chosen_comp)
    temp = 0.75 if variant > 0 else 0.4

    if model.startswith("groq:"):
        key = get_groq_api_key()
        if not key:
            return _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
        try:
            text = await _generate_with_groq(prompt, key, temperature=temp)
            parsed = _parse_tagged_output(text)
            return _assemble_session(parsed, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
        except Exception:
            return _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)

    if not is_ollama_running():
        if not ensure_ollama_running(wait_seconds=4.0):
            return _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)

    payload = {
        "model": model,
        "stream": False,
        "keep_alive": "30m",
        "options": {
            "temperature": temp,
            "num_ctx": 768,
            "num_predict": 200,
            "num_thread": PHYSICAL_THREADS,
            "num_batch": 256,
        },
        "messages": [
            {
                "role": "system",
                "content": "Docente Inicial MINEDU. Responde SOLO las 8 líneas con las etiquetas exactas, sin JSON ni texto extra.",
            },
            {"role": "user", "content": prompt},
        ],
    }

    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            resp = await client.post(f"{OLLAMA_BASE_URL}/api/chat", json=payload)
            resp.raise_for_status()
            text = (resp.json().get("message") or {}).get("content", "")
        parsed = _parse_tagged_output(text)
        return _assemble_session(parsed, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
    except Exception:
        return _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)


async def stream_session_with_ollama(
    titulo: str,
    fecha: str,
    taller: str = "",
    edad: str = "4 años",
    nombre_proyecto: str = "",
    situacion_significativa: str = "",
    competencia_id: Optional[str] = None,
    model: str = "instant:minedu",
    variant: int = 0,
) -> AsyncGenerator[str, None]:
    t0 = time.time()
    chosen_comp = get_competencia_by_id(competencia_id) or infer_competencia(titulo, taller)
    fallback = _instant_pedagogical_fields(titulo, taller, edad, nombre_proyecto, chosen_comp, variant=variant)

    try:
        if not model or model.startswith("instant:"):
            sesion = _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
            yield json.dumps({"type": "done", "elapsed": round(time.time() - t0, 2), "sesion": sesion}) + "\n"
            return

        prompt = _build_plain_tag_prompt(titulo, taller, edad, variant=variant, chosen_comp=chosen_comp)
        temp = 0.75 if variant > 0 else 0.4

        if model.startswith("groq:"):
            key = get_groq_api_key()
            if not key:
                sesion = _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
                yield json.dumps({"type": "done", "elapsed": round(time.time() - t0, 2), "sesion": sesion}) + "\n"
                return
            yield json.dumps({"type": "progress", "tokens": 10, "pct": 45, "elapsed": round(time.time() - t0, 1)}) + "\n"
            text = await _generate_with_groq(prompt, key, temperature=temp)
            parsed = _parse_tagged_output(text)
            sesion = _assemble_session(parsed, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
            yield json.dumps({"type": "done", "elapsed": round(time.time() - t0, 1), "sesion": sesion}) + "\n"
            return

        if not is_ollama_running():
            if not ensure_ollama_running(wait_seconds=4.0):
                sesion = _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
                yield json.dumps({"type": "done", "elapsed": round(time.time() - t0, 2), "sesion": sesion}) + "\n"
                return

        payload = {
            "model": model,
            "stream": True,
            "keep_alive": "30m",
            "options": {
                "temperature": temp,
                "num_ctx": 768,
                "num_predict": 200,
                "num_thread": PHYSICAL_THREADS,
                "num_batch": 256,
            },
            "messages": [
                {
                    "role": "system",
                    "content": "Docente Inicial MINEDU. Responde SOLO las 8 líneas con las etiquetas exactas, sin JSON ni texto extra.",
                },
                {"role": "user", "content": prompt},
            ],
        }

        chunks: List[str] = []
        token_count = 0
        async with httpx.AsyncClient(timeout=120.0) as client:
            async with client.stream("POST", f"{OLLAMA_BASE_URL}/api/chat", json=payload) as resp:
                resp.raise_for_status()
                async for line in resp.aiter_lines():
                    if not line:
                        continue
                    pkt = json.loads(line)
                    piece = (pkt.get("message") or {}).get("content", "")
                    if piece:
                        chunks.append(piece)
                        token_count += 1
                        if token_count % 5 == 0:
                            pct = min(96, int((token_count / 165) * 100))
                            yield json.dumps(
                                {
                                    "type": "progress",
                                    "tokens": token_count,
                                    "pct": pct,
                                    "elapsed": round(time.time() - t0, 1),
                                }
                            ) + "\n"
                    if pkt.get("done"):
                        break

        parsed = _parse_tagged_output("".join(chunks))
        sesion = _assemble_session(parsed, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
        yield json.dumps({"type": "done", "elapsed": round(time.time() - t0, 1), "sesion": sesion}) + "\n"
    except Exception:
        # Si Ollama falla o el modelo no está cargado, respaldar siempre con la variante pedagógica instantánea
        sesion = _assemble_session(fallback, titulo, fecha, taller, chosen_comp, fallback, variant=variant)
        yield json.dumps({"type": "done", "elapsed": round(time.time() - t0, 2), "sesion": sesion}) + "\n"


async def generate_situacion_with_ollama(
    nombre_proyecto: str,
    edad: str,
    titulos: List[str],
    model: str = "instant:minedu",
    variant: int = 0,
) -> str:
    proy = (nombre_proyecto or "NUESTRO PROYECTO DE APRENDIZAJE").strip()
    muestra = ", ".join(t.strip() for t in titulos[:6] if t and t.strip())
    act_ref = muestra or "juegos cooperativos, cuentos, canciones, indagaciones y talleres artísticos"
    v = abs(int(variant or 0)) % 4

    instant_variants = [
        (
            f"En el aula de {edad}, durante las actividades cotidianas y el juego libre en sectores, los niños y las niñas muestran gran curiosidad, entusiasmo e interés "
            f"por participar en experiencias vinculadas a «{proy}» ({act_ref}), "
            "compartiendo espontáneamente sus ideas, escuchando a sus compañeros y fortaleciendo los lazos de amistad y sana convivencia.\n\n"
            f"Frente a este interés del grupo, nos planteamos los siguientes retos pedagógicos: ¿Qué sabemos acerca de «{proy}» y qué nos gustaría descubrir? "
            "¿Cómo podemos organizarnos para participar todos respetando nuestras cualidades y diferencias? ¿Qué actividades creativas realizaremos juntos para aprender y celebrar?\n\n"
            "A partir de estas preguntas retadoras, los niños y las niñas protagonizarán experiencias lúdicas, comunicativas, artísticas, motrices y matemáticas "
            "que potenciarán su expresión oral, comprensión de textos, autonomía, empatía y resolución de problemas con material concreto."
        ),
        (
            f"Los niños y las niñas de {edad} dialogan con alegría durante la asamblea matutina sobre sus vivencias familiares y del jardín, surgiendo su motivación por explorar "
            f"el proyecto «{proy}». Se observa que disfrutan trabajar en equipo, hacer preguntas curiosas y expresarse a través del juego, el arte y el movimiento "
            f"en actividades como: {act_ref}.\n\n"
            f"Ante esta situación significativa, proponemos las siguientes preguntas movilizadoras: ¿Cómo podemos planificar juntos nuestro proyecto «{proy}»? "
            "¿De qué manera podemos expresar nuestras emociones, talentos e ideas para que todos se sientan valorados e incluidos? ¿Cómo compartiremos con la comunidad educativa lo aprendido?\n\n"
            "Durante el desarrollo de la experiencia, movilizarán competencias de Comunicación, Personal Social, Matemática, Psicomotricidad y Ciencia y Tecnología "
            "en un clima afectivo, inclusivo y lleno de disfrute."
        ),
        (
            f"En nuestra aula de {edad}, se ha identificado la oportunidad de fortalecer la expresión oral, el trabajo colaborativo, el pensamiento matemático y la creatividad "
            f"partiendo de los intereses genuinos de los niños y las niñas en torno a «{proy}». Durante los momentos de recreo y asamblea, comentan con entusiasmo sobre "
            f"{act_ref}, deseando ser protagonistas de sus propios descubrimientos.\n\n"
            f"Por ello, asumimos como grupo los siguientes desafíos: ¿Qué actividades divertidas podemos realizar en «{proy}»? "
            "¿Qué acuerdos de buen trato necesitamos practicar para jugar, investigar y crear en armonía? ¿Cómo presentaremos nuestras producciones y cuentos creados en clase?\n\n"
            "Esta experiencia de aprendizaje integrará el enfoque de derechos, inclusión y orientación al bien común del CNEB (MINEDU), "
            "garantizando aprendizajes vivenciales mediante el juego simbólico y la manipulación de materiales concretos."
        ),
        (
            f"Durante las primeras conversaciones de la semana en el aula de {edad}, los niños y las niñas manifestaron gran emoción e iniciativa frente a la temática "
            f"«{proy}», planteando ideas creativas para desarrollar experiencias como {act_ref}. Asimismo, se evidencia la importancia de seguir afianzando "
            "la escucha activa, la autonomía, el conteo vivencial y la producción de textos a su manera.\n\n"
            f"En este contexto, planteamos los retos que guiarán nuestra aventura pedagógica: ¿Qué queremos lograr con nuestro proyecto «{proy}»? "
            "¿Cómo resolveremos juntos los juegos matemáticos, lecturas de imágenes y talleres del aula? ¿Qué mensaje construiremos para nuestras familias y compañeros?\n\n"
            "A través de sesiones dinámicas y atención a la diversidad (DUA), cada niño y niña construirá aprendizajes significativos desarrollando seguridad, "
            "identidad, expresión artística y habilidades comunicativas."
        ),
    ]

    if not model or model.startswith("instant:"):
        return instant_variants[v]

    prompt = (
        f"Redacta la Situación Significativa (variante #{v + 1}) en 3 párrafos claros con preguntas retadoras para Educación Inicial ({edad}), "
        f"proyecto '{proy}'. Actividades: {act_ref}."
    )
    try:
        if model.startswith("groq:") and get_groq_api_key():
            return (await _generate_with_groq(prompt, get_groq_api_key(), temperature=0.7)).strip() or instant_variants[v]

        if is_ollama_running():
            async with httpx.AsyncClient(timeout=60.0) as client:
                resp = await client.post(
                    f"{OLLAMA_BASE_URL}/api/chat",
                    json={
                        "model": model,
                        "stream": False,
                        "options": {"temperature": 0.7, "num_ctx": 768, "num_predict": 220, "num_thread": PHYSICAL_THREADS},
                        "messages": [{"role": "user", "content": prompt}],
                    },
                )
                resp.raise_for_status()
                out = str((resp.json().get("message") or {}).get("content", "")).strip()
                if out:
                    return out
    except Exception:
        pass

    return instant_variants[v]
