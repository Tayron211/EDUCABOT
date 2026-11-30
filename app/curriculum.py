"""
Currículo Nacional de la Educación Básica - Educación Inicial (Ciclo II: 3, 4 y 5 años) - MINEDU Perú.
Contiene las Áreas, Competencias, Estándares de Aprendizaje y Capacidades oficiales exactas
para garantizar precisión pedagógica al generar sesiones con modelos locales (Ollama).
"""

from typing import Dict, List, Optional
import unicodedata

COMPETENCIAS_INICIAL: List[Dict[str, object]] = [
    {
        "id": "com_oral",
        "area": "COMUNICACIÓN",
        "competencia": "Se comunica oralmente en su lengua materna.",
        "estandar": (
            "Se comunica oralmente mediante diversos tipos de textos; identifica información explícita; "
            "realiza inferencias sencillas a partir de esta información e interpreta recursos no verbales y "
            "paraverbales de las personas de su entorno. Opina sobre lo que más/menos le gustó del contenido "
            "del texto. Se expresa espontáneamente a partir de sus conocimientos previos, con el propósito de "
            "interactuar con uno o más interlocutores conocidos en una situación comunicativa. Desarrolla sus "
            "ideas manteniéndose por lo general en el tema; utiliza vocabulario de uso frecuente y una "
            "pronunciación entendible, se apoya en gestos y lenguaje corporal. En un intercambio, generalmente "
            "participa y responde en forma pertinente a lo que le dicen."
        ),
        "capacidades": [
            "Obtiene información del texto oral.",
            "Infiere e interpreta información del texto oral.",
            "Adecúa, organiza y desarrolla el texto de forma coherente y cohesionada.",
            "Utiliza recursos no verbales y paraverbales de forma estratégica.",
            "Interactúa estratégicamente con distintos interlocutores.",
            "Reflexiona y evalúa la forma, el contenido y contexto del texto oral.",
        ],
        "keywords": [
            "proyecto", "conversamos", "dialogamos", "cuento", "narrar", "palabras", "palmadas",
            "sílabas", "retahíla", "rima", "adivinanza", "presentamos", "compartimos", "comunicamos",
            "hablamos", "preguntas", "video", "escuchamos",
        ],
    },
    {
        "id": "com_lee",
        "area": "COMUNICACIÓN",
        "competencia": "Lee diversos tipos de textos escritos en su lengua materna.",
        "estandar": (
            "Lee diversos tipos de textos que tratan temas reales o imaginarios que le son cotidianos, en los "
            "que predominan palabras conocidas y que se acompañan con ilustraciones. Construye hipótesis o "
            "predicciones sobre la información contenida en los textos y demuestra comprensión de las "
            "ilustraciones y de algunos símbolos escritos que transmiten información. Expresa sus gustos y "
            "preferencias en relación a los textos leídos a partir de su propia experiencia. Utiliza algunas "
            "convenciones básicas de los textos escritos."
        ),
        "capacidades": [
            "Obtiene información del texto escrito.",
            "Infiere e interpreta información del texto escrito.",
            "Reflexiona y evalúa la forma, el contenido y contexto del texto escrito.",
        ],
        "keywords": [
            "lee", "leemos", "afiche", "imágenes", "observamos imágenes", "comprendemos un cuento",
            "historia", "reconstruir", "texto", "cartel", "receta", "etiqueta",
        ],
    },
    {
        "id": "com_escribe",
        "area": "COMUNICACIÓN",
        "competencia": "Escribe diversos tipos de textos en su lengua materna.",
        "estandar": (
            "Escribe a partir de sus hipótesis de escritura diversos tipos de textos sobre temas variados "
            "considerando el propósito y el destinatario a partir de su experiencia previa. Desarrolla sus "
            "ideas en torno a un tema con la intención de transmitir ideas o emociones. Sigue la linealidad "
            "y direccionalidad de la escritura."
        ),
        "capacidades": [
            "Adecúa el texto a la situación comunicativa.",
            "Organiza y desarrolla las ideas de forma coherente y cohesionada.",
            "Utiliza convenciones del lenguaje escrito de forma pertinente.",
            "Reflexiona y evalúa la forma, el contenido y contexto del texto escrito.",
        ],
        "keywords": [
            "escribe", "escribimos", "creamos un cuento", "carta", "invitación", "tarjeta",
            "vocal", "nombre", "producimos",
        ],
    },
    {
        "id": "com_arte",
        "area": "COMUNICACIÓN",
        "competencia": "Crea proyectos desde los lenguajes artísticos.",
        "estandar": (
            "Crea proyectos artísticos al experimentar y manipular libremente diversos medios y materiales "
            "para descubrir sus propiedades expresivas. Explora los elementos básicos de los lenguajes del "
            "arte como el sonido, los colores y el movimiento. Explora sus propias ideas imaginativas que "
            "construye a partir de sus vivencias y las transforma en algo nuevo mediante el juego simbólico, "
            "el dibujo, la pintura, la construcción, la música y el movimiento creativo. Comparte "
            "espontáneamente sus experiencias y creaciones."
        ),
        "capacidades": [
            "Explora y experimenta los lenguajes del arte.",
            "Aplica procesos creativos.",
            "Socializa sus procesos y proyectos.",
        ],
        "keywords": [
            "canciones", "criollas", "música", "danzamos", "carnaval", "baile", "pintamos",
            "dibujo", "decorando", "arte", "teatro", "dramatizamos", "manualidad", "collage",
            "colores", "artística",
        ],
    },
    {
        "id": "mat_cantidad",
        "area": "MATEMÁTICA",
        "competencia": "Resuelve problemas de cantidad.",
        "estandar": (
            "Resuelve problemas referidos a relacionar objetos de su entorno según sus características "
            "perceptuales; agrupar, ordenar hasta el quinto lugar, seriar hasta 5 objetos, comparar "
            "cantidades de objetos y pesos, agregar y quitar hasta 5 elementos, realizando representaciones "
            "con su cuerpo, material concreto o dibujos. Expresa la cantidad de hasta 10 objetos, usando "
            "estrategias como el conteo. Usa cuantificadores: 'muchos', 'pocos', 'ninguno', y expresiones: "
            "'más que', 'menos que'. Expresa el peso de los objetos 'pesa más', 'pesa menos' y el tiempo "
            "con nociones temporales como 'antes o después', 'ayer', 'hoy' o 'mañana'."
        ),
        "capacidades": [
            "Traduce cantidades a expresiones numéricas.",
            "Comunica su comprensión sobre los números y las operaciones.",
            "Usa estrategias y procedimientos de estimación y cálculo.",
        ],
        "keywords": [
            "contando", "colecciones", "cantidades", "menor a mayor", "mayor a menor", "número",
            "cantidad", "secuencias", "seriamos", "agrupamos", "clasificamos", "muchos", "pocos",
            "correspondencia", "ascendentes", "descendentes", "brocheta",
        ],
    },
    {
        "id": "mat_forma",
        "area": "MATEMÁTICA",
        "competencia": "Resuelve problemas de forma, movimiento y localización.",
        "estandar": (
            "Resuelve problemas al relacionar los objetos del entorno con formas bidimensionales y "
            "tridimensionales. Expresa la ubicación de personas en relación a objetos en el espacio "
            "'cerca de', 'lejos de', 'al lado de', y de desplazamientos 'hacia adelante', 'hacia atrás', "
            "'hacia un lado', 'hacia el otro'. Así también expresa la comparación de la longitud de dos "
            "objetos: 'es más largo que', 'es más corto que'. Emplea estrategias para resolver problemas, "
            "al construir objetos con material concreto o realizar desplazamientos en el espacio."
        ),
        "capacidades": [
            "Modela objetos con formas geométricas y sus transformaciones.",
            "Comunica su comprensión sobre las formas y relaciones geométricas.",
            "Usa estrategias y procedimientos para orientarse en el espacio.",
        ],
        "keywords": [
            "figuras geométricas", "círculo", "cuadrado", "triángulo", "ubicación", "espacio",
            "cerca", "lejos", "arriba", "abajo", "longitud", "tamaño", "desplazamiento", "laberinto",
        ],
    },
    {
        "id": "ps_convive",
        "area": "PERSONAL SOCIAL",
        "competencia": "Convive y participa democráticamente en la búsqueda del bien común.",
        "estandar": (
            "Convive y participa democráticamente cuando interactúa de manera respetuosa con sus compañeros "
            "desde su propia iniciativa, cumple con sus deberes y se interesa por conocer más sobre las "
            "diferentes costumbres y características de las personas de su entorno inmediato. Participa y "
            "propone acuerdos y normas de convivencia para el bien común. Realiza acciones con otros para "
            "el buen uso de los espacios, materiales y recursos comunes."
        ),
        "capacidades": [
            "Interactúa con todas las personas.",
            "Construye normas, y asume acuerdos y leyes.",
            "Participa en acciones que promueven el bienestar común.",
        ],
        "keywords": [
            "inclusión", "importantes", "valiosos", "respeto", "normas", "acuerdos", "familia",
            "aniversario", "comunidad", "amigos", "compañeros", "derechos", "deberes", "convivencia",
            "celebramos", "compartir", "integración",
        ],
    },
    {
        "id": "ps_identidad",
        "area": "PERSONAL SOCIAL",
        "competencia": "Construye su identidad.",
        "estandar": (
            "Construye su identidad al tomar conciencia de los aspectos que lo hacen único. Se identifica "
            "en algunas de sus características físicas, así como sus cualidades e intereses, gustos y "
            "preferencias. Se siente miembro de su familia y del grupo de aula al que pertenece. Practica "
            "hábitos saludables reconociendo que son importantes para él. Actúa de manera autónoma en las "
            "actividades que realiza y es capaz de tomar decisiones, desde sus posibilidades y considerando "
            "a los demás. Expresa sus emociones e identifica el motivo que las originan. Busca y acepta la "
            "compañía de un adulto significativo ante situaciones que lo hacen sentir vulnerable, inseguro, "
            "con ira, triste o alegre."
        ),
        "capacidades": [
            "Se valora a sí mismo.",
            "Autorregula sus emociones.",
        ],
        "keywords": [
            "emociones", "identidad", "soy único", "autoestima", "hábitos", "higiene", "alimentos",
            "lonchera", "cuerpo", "cuidamos", "gustos", "preferencias", "mini chef",
        ],
    },
    {
        "id": "psico_motricidad",
        "area": "PSICOMOTRIZ",
        "competencia": "Se desenvuelve de manera autónoma a través de su motricidad.",
        "estandar": (
            "Se desenvuelve de manera autónoma a través de su motricidad cuando explora y descubre su lado "
            "dominante y sus posibilidades de movimiento por propia iniciativa en situaciones cotidianas. "
            "Realiza acciones motrices básicas en las que coordina movimientos para desplazarse con "
            "seguridad y utiliza objetos con precisión, orientándose y regulando sus acciones en relación "
            "a estos, a las personas, el espacio y el tiempo. Expresa corporalmente sus sensaciones, "
            "emociones y sentimientos a través del tono, gesto, posturas, ritmo y movimiento en situaciones "
            "de juego."
        ),
        "capacidades": [
            "Comprende su cuerpo.",
            "Se expresa corporalmente.",
        ],
        "keywords": [
            "motricidad", "psicomotriz", "movimiento", "cuerpo", "correr", "saltar", "equilibrio",
            "coordinación", "ritmo", "velocidad", "circuitos", "pelotas", "aros",
        ],
    },
    {
        "id": "cyt_indaga",
        "area": "CIENCIA Y TECNOLOGÍA",
        "competencia": "Indaga mediante métodos científicos para construir sus conocimientos.",
        "estandar": (
            "Explora los objetos, el espacio y hechos que acontecen en su entorno, hace preguntas con base "
            "en su curiosidad, propone posibles respuestas, obtiene información al observar, manipular y "
            "describir; compara aspectos del objeto o fenómeno para comprobar la respuesta y expresa en "
            "forma oral o gráfica lo que hizo y aprendió."
        ),
        "capacidades": [
            "Problematiza situaciones para hacer indagación.",
            "Diseña estrategias para hacer indagación.",
            "Genera y registra datos o información.",
            "Analiza datos e información.",
            "Evalúa y comunica el proceso y resultado de su indagación.",
        ],
        "keywords": [
            "experimento", "planta", "animales", "naturaleza", "agua", "mezcla", "indaga",
            "exploramos", "ciencia", "medio ambiente", "reciclaje", "frutas", "semillas",
        ],
    },
]

COMPETENCIAS_BY_ID: Dict[str, Dict[str, object]] = {
    c["id"]: c for c in COMPETENCIAS_INICIAL
}


def _norm(text: str) -> str:
    text = unicodedata.normalize("NFD", (text or "").lower())
    return "".join(ch for ch in text if unicodedata.category(ch) != "Mn")


def get_competencia_by_id(comp_id: Optional[str]) -> Optional[Dict[str, object]]:
    if not comp_id:
        return None
    return COMPETENCIAS_BY_ID.get(comp_id.strip())


def infer_competencia(titulo: str, taller: str = "", hint_id: Optional[str] = None) -> Dict[str, object]:
    """Resuelve la competencia oficial MINEDU priorizando el título de la sesión sobre el taller."""
    if hint_id and hint_id in COMPETENCIAS_BY_ID:
        return COMPETENCIAS_BY_ID[hint_id]

    t_title = _norm(titulo)
    t_taller = _norm(taller)
    best = COMPETENCIAS_INICIAL[0]
    best_score = -1

    for comp in COMPETENCIAS_INICIAL:
        score = 0
        for kw in comp["keywords"]:
            nkw = _norm(kw)
            weight = 2 if " " in kw else 1
            if nkw in t_title:
                score += weight * 3
            elif nkw in t_taller:
                score += weight
        if score > best_score:
            best_score = score
            best = comp

    return best


def list_competencias_summary() -> List[Dict[str, str]]:
    return [
        {
            "id": str(c["id"]),
            "area": str(c["area"]),
            "competencia": str(c["competencia"]),
        }
        for c in COMPETENCIAS_INICIAL
    ]
