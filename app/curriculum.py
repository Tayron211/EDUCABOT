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
        "procesos_didacticos": [
            {
                "paso": "Antes del discurso",
                "descripcion": "Se define para qué y con quién se comunicará; organiza lo que desea expresar.",
            },
            {
                "paso": "Durante el discurso",
                "descripcion": "Expresa ideas, narra, describe, pregunta, responde e interactúa; escucha a los demás.",
            },
            {
                "paso": "Después del discurso",
                "descripcion": "Comenta lo comunicado, recupera información y reflexiona sobre lo expresado.",
            },
        ],
        "consideracion_didactica": "Esta secuencia es una adaptación orientadora para situaciones de comunicación oral en Inicial.",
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
        "procesos_didacticos": [
            {
                "paso": "Antes de la lectura",
                "descripcion": "Observa la portada, imágenes y título; activa saberes previos y formula predicciones.",
            },
            {
                "paso": "Durante la lectura",
                "descripcion": "Escucha o explora el texto, construye significados, anticipa acontecimientos y responde preguntas.",
            },
            {
                "paso": "Después de la lectura",
                "descripcion": "Comenta, interpreta, relaciona información y expresa opiniones sobre el texto.",
            },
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
        "procesos_didacticos": [
            {
                "paso": "Planificación",
                "descripcion": "Conversa sobre qué escribirá, para quién y con qué propósito.",
            },
            {
                "paso": "Textualización",
                "descripcion": "Produce sus ideas mediante dibujos, grafismos, letras y escrituras de acuerdo con sus hipótesis.",
            },
            {
                "paso": "Revisión",
                "descripcion": "Observa lo producido, comenta si comunica lo que quería y realiza ajustes con acompañamiento docente.",
            },
        ],
        "consideracion_didactica": "Se valoran las aproximaciones a la escritura; no se exige que todos escriban convencionalmente.",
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
        "procesos_didacticos": [
            {
                "paso": "Exploración y experimentación",
                "descripcion": "Prueba materiales, sonidos, movimientos, gestos y recursos artísticos.",
            },
            {
                "paso": "Desarrollo de la propuesta creativa",
                "descripcion": "Combina recursos y desarrolla ideas propias mediante uno o más lenguajes artísticos.",
            },
            {
                "paso": "Socialización",
                "descripcion": "Comparte sus procesos y producciones con otros.",
            },
            {
                "paso": "Reflexión",
                "descripcion": "Comenta qué hizo, cómo lo hizo y qué descubrió.",
            },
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
        "procesos_didacticos": [
            {
                "paso": "Familiarización con el problema",
                "descripcion": "Comprende la situación y reconoce qué necesita averiguar o resolver.",
            },
            {
                "paso": "Búsqueda y ejecución de estrategias",
                "descripcion": "Propone y prueba formas de resolver utilizando objetos, materiales y acciones.",
            },
            {
                "paso": "Socialización de representaciones",
                "descripcion": "Muestra y explica sus procedimientos mediante material concreto, gestos, dibujos o expresiones verbales.",
            },
            {
                "paso": "Reflexión y formalización",
                "descripcion": "Revisa lo realizado y reconoce las relaciones matemáticas involucradas, con mediación docente.",
            },
            {
                "paso": "Planteamiento de otros problemas",
                "descripcion": "Enfrenta nuevas situaciones vinculadas con lo aprendido.",
            },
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
        "procesos_didacticos": [
            {
                "paso": "Familiarización con el problema",
                "descripcion": "Comprende la situación espacial o geométrica planteada.",
            },
            {
                "paso": "Búsqueda y ejecución de estrategias",
                "descripcion": "Explora, manipula, construye, se desplaza y prueba soluciones.",
            },
            {
                "paso": "Socialización de representaciones",
                "descripcion": "Comunica sus procedimientos mediante movimientos, objetos, construcciones, dibujos y explicaciones.",
            },
            {
                "paso": "Reflexión y formalización",
                "descripcion": "Reconoce relaciones de forma, ubicación, desplazamiento y orientación.",
            },
            {
                "paso": "Planteamiento de otros problemas",
                "descripcion": "Aplica lo aprendido en nuevas situaciones espaciales.",
            },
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
        "procesos_didacticos": [
            {
                "paso": "Problematización",
                "descripcion": "Se presenta una situación cotidiana relacionada con la convivencia.",
            },
            {
                "paso": "Análisis de situaciones",
                "descripcion": "Observan lo ocurrido, identifican a los involucrados y comentan posibles consecuencias.",
            },
            {
                "paso": "Diálogo y reflexión",
                "descripcion": "Expresan sus ideas y escuchan las opiniones de sus compañeros.",
            },
            {
                "paso": "Toma de decisiones",
                "descripcion": "Proponen soluciones y acuerdos para atender la situación.",
            },
            {
                "paso": "Participación",
                "descripcion": "Ponen en práctica acciones que favorecen el bienestar común.",
            },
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
        "procesos_didacticos": [
            {
                "paso": "Vivencia de experiencias",
                "descripcion": "Participan en situaciones que les permiten conocerse y reconocerse.",
            },
            {
                "paso": "Reconocimiento de sí mismos",
                "descripcion": "Identifican características, cualidades, gustos, preferencias y posibilidades.",
            },
            {
                "paso": "Expresión de emociones",
                "descripcion": "Comunican lo que sienten y reconocen progresivamente las emociones de los demás.",
            },
            {
                "paso": "Valoración personal",
                "descripcion": "Reconocen sus fortalezas y aquello que pueden seguir desarrollando.",
            },
            {
                "paso": "Reflexión",
                "descripcion": "Comentan cómo se sienten y cómo sus acciones influyen en sí mismos y en los demás.",
            },
        ],
        "keywords": [
            "emociones", "identidad", "soy único", "autoestima", "hábitos", "higiene", "alimentos",
            "lonchera", "cuerpo", "cuidamos", "gustos", "preferencias", "mini chef",
        ],
    },
    {
        "id": "ps_religion",
        "area": "PERSONAL SOCIAL",
        "competencia": (
            "Construye su identidad como persona humana, amada por Dios, digna, libre y trascendente, "
            "comprendiendo la doctrina de su propia religión, abierto al diálogo con las que le son cercanas."
        ),
        "estandar": (
            "Realiza acciones por propia iniciativa para agradecer el amor que recibe de su familia y de su "
            "entorno. Participa de acciones que muestren su solidaridad y generosidad hacia su prójimo como "
            "muestra del amor que recibe de Dios."
        ),
        "capacidades": [
            "Conoce a Dios y asume su identidad religiosa y espiritual como persona digna, libre y trascendente.",
            "Cultiva y valora las manifestaciones religiosas de su entorno argumentando su fe de manera comprensible y respetuosa.",
        ],
        "procesos_didacticos": [
            {
                "paso": "Observación de situaciones",
                "descripcion": "De la vida cotidiana relacionadas con el amor, el cuidado y la solidaridad.",
            },
            {
                "paso": "Escucha y comprensión de relatos bíblicos",
                "descripcion": "Y otras narraciones propias de la experiencia religiosa.",
            },
            {
                "paso": "Reflexión",
                "descripcion": "Sobre el amor de Dios y su relación con la vida cotidiana.",
            },
            {
                "paso": "Expresión",
                "descripcion": "De experiencias, sentimientos y preguntas vinculadas con su vivencia espiritual.",
            },
            {
                "paso": "Vivencia de valores",
                "descripcion": "Mediante acciones de amor, respeto, ayuda y solidaridad.",
            },
        ],
        "keywords": [
            "dios", "jesus", "jesús", "navidad", "oración", "oracion", "relato bíblico", "biblia",
            "solidaridad", "amor", "bendición", "gracias", "fe", "religión", "religion",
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
        "procesos_didacticos": [
            {
                "paso": "Asamblea",
                "descripcion": "Diálogo inicial, presentación de materiales y construcción de acuerdos de cuidado.",
            },
            {
                "paso": "Expresividad motriz",
                "descripcion": "Movimiento libre y exploración de las posibilidades del cuerpo.",
            },
            {
                "paso": "Desarrollo de la actividad motriz",
                "descripcion": "Experiencias de desplazamiento, equilibrio, coordinación, saltos, giros y manipulación.",
            },
            {
                "paso": "Relajación",
                "descripcion": "Respiración, descanso y recuperación progresiva de la calma.",
            },
            {
                "paso": "Expresión gráfico-plástica",
                "descripcion": "Representación de lo vivido mediante dibujos, modelado u otras formas expresivas, cuando corresponda.",
            },
            {
                "paso": "Cierre",
                "descripcion": "Verbalización de la experiencia y reflexión sobre los movimientos, retos y descubrimientos.",
            },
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
        "procesos_didacticos": [
            {
                "paso": "Problematización",
                "descripcion": "Observa un hecho o fenómeno y plantea preguntas que pueden investigarse.",
            },
            {
                "paso": "Planteamiento de hipótesis",
                "descripcion": "Expresa posibles respuestas o explicaciones a sus preguntas.",
            },
            {
                "paso": "Elaboración del plan de acción",
                "descripcion": "Propone qué hará, qué materiales utilizará y cómo recogerá información.",
            },
            {
                "paso": "Recojo y registro de datos",
                "descripcion": "Observa, explora, manipula, experimenta y registra sus hallazgos mediante dibujos, marcas, fotografías u otros recursos.",
            },
            {
                "paso": "Análisis de resultados",
                "descripcion": "Compara la información obtenida y revisa sus ideas iniciales.",
            },
            {
                "paso": "Estructuración del saber construido",
                "descripcion": "Construye explicaciones sencillas basadas en lo observado y registrado.",
            },
            {
                "paso": "Evaluación y comunicación",
                "descripcion": "Comunica sus descubrimientos y comenta qué hizo y qué aprendió.",
            },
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


def list_competencias_summary() -> List[Dict[str, object]]:
    return [
        {
            "id": str(c["id"]),
            "area": str(c["area"]),
            "competencia": str(c["competencia"]),
            "procesos_didacticos": [p["paso"] for p in c.get("procesos_didacticos", [])],
        }
        for c in COMPETENCIAS_INICIAL
    ]
