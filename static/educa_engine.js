(function(){
// Auto-generado desde app/curriculum.py y app/ollama_service.py
// Motor Pedagógico IA MINEDU (Cloudflare Pages Edge Runtime)

const COMPETENCIAS_INICIAL = [
  {
    "id": "com_oral",
    "area": "COMUNICACIÓN",
    "competencia": "Se comunica oralmente en su lengua materna.",
    "estandar": "Se comunica oralmente mediante diversos tipos de textos; identifica información explícita; realiza inferencias sencillas a partir de esta información e interpreta recursos no verbales y paraverbales de las personas de su entorno. Opina sobre lo que más/menos le gustó del contenido del texto. Se expresa espontáneamente a partir de sus conocimientos previos, con el propósito de interactuar con uno o más interlocutores conocidos en una situación comunicativa. Desarrolla sus ideas manteniéndose por lo general en el tema; utiliza vocabulario de uso frecuente y una pronunciación entendible, se apoya en gestos y lenguaje corporal. En un intercambio, generalmente participa y responde en forma pertinente a lo que le dicen.",
    "capacidades": [
      "Obtiene información del texto oral.",
      "Infiere e interpreta información del texto oral.",
      "Adecúa, organiza y desarrolla el texto de forma coherente y cohesionada.",
      "Utiliza recursos no verbales y paraverbales de forma estratégica.",
      "Interactúa estratégicamente con distintos interlocutores.",
      "Reflexiona y evalúa la forma, el contenido y contexto del texto oral."
    ],
    "procesos_didacticos": [
      {
        "paso": "Antes del discurso",
        "descripcion": "Se define para qué y con quién se comunicará; organiza lo que desea expresar."
      },
      {
        "paso": "Durante el discurso",
        "descripcion": "Expresa ideas, narra, describe, pregunta, responde e interactúa; escucha a los demás."
      },
      {
        "paso": "Después del discurso",
        "descripcion": "Comenta lo comunicado, recupera información y reflexiona sobre lo expresado."
      }
    ],
    "consideracion_didactica": "Esta secuencia es una adaptación orientadora para situaciones de comunicación oral en Inicial.",
    "keywords": [
      "proyecto",
      "conversamos",
      "dialogamos",
      "cuento",
      "narrar",
      "palabras",
      "palmadas",
      "sílabas",
      "retahíla",
      "rima",
      "adivinanza",
      "presentamos",
      "compartimos",
      "comunicamos",
      "hablamos",
      "preguntas",
      "video",
      "escuchamos"
    ]
  },
  {
    "id": "com_lee",
    "area": "COMUNICACIÓN",
    "competencia": "Lee diversos tipos de textos escritos en su lengua materna.",
    "estandar": "Lee diversos tipos de textos que tratan temas reales o imaginarios que le son cotidianos, en los que predominan palabras conocidas y que se acompañan con ilustraciones. Construye hipótesis o predicciones sobre la información contenida en los textos y demuestra comprensión de las ilustraciones y de algunos símbolos escritos que transmiten información. Expresa sus gustos y preferencias en relación a los textos leídos a partir de su propia experiencia. Utiliza algunas convenciones básicas de los textos escritos.",
    "capacidades": [
      "Obtiene información del texto escrito.",
      "Infiere e interpreta información del texto escrito.",
      "Reflexiona y evalúa la forma, el contenido y contexto del texto escrito."
    ],
    "procesos_didacticos": [
      {
        "paso": "Antes de la lectura",
        "descripcion": "Observa la portada, imágenes y título; activa saberes previos y formula predicciones."
      },
      {
        "paso": "Durante la lectura",
        "descripcion": "Escucha o explora el texto, construye significados, anticipa acontecimientos y responde preguntas."
      },
      {
        "paso": "Después de la lectura",
        "descripcion": "Comenta, interpreta, relaciona información y expresa opiniones sobre el texto."
      }
    ],
    "keywords": [
      "lee",
      "leemos",
      "afiche",
      "imágenes",
      "observamos imágenes",
      "comprendemos un cuento",
      "historia",
      "reconstruir",
      "texto",
      "cartel",
      "receta",
      "etiqueta"
    ]
  },
  {
    "id": "com_escribe",
    "area": "COMUNICACIÓN",
    "competencia": "Escribe diversos tipos de textos en su lengua materna.",
    "estandar": "Escribe a partir de sus hipótesis de escritura diversos tipos de textos sobre temas variados considerando el propósito y el destinatario a partir de su experiencia previa. Desarrolla sus ideas en torno a un tema con la intención de transmitir ideas o emociones. Sigue la linealidad y direccionalidad de la escritura.",
    "capacidades": [
      "Adecúa el texto a la situación comunicativa.",
      "Organiza y desarrolla las ideas de forma coherente y cohesionada.",
      "Utiliza convenciones del lenguaje escrito de forma pertinente.",
      "Reflexiona y evalúa la forma, el contenido y contexto del texto escrito."
    ],
    "procesos_didacticos": [
      {
        "paso": "Planificación",
        "descripcion": "Conversa sobre qué escribirá, para quién y con qué propósito."
      },
      {
        "paso": "Textualización",
        "descripcion": "Produce sus ideas mediante dibujos, grafismos, letras y escrituras de acuerdo con sus hipótesis."
      },
      {
        "paso": "Revisión",
        "descripcion": "Observa lo producido, comenta si comunica lo que quería y realiza ajustes con acompañamiento docente."
      }
    ],
    "consideracion_didactica": "Se valoran las aproximaciones a la escritura; no se exige que todos escriban convencionalmente.",
    "keywords": [
      "escribe",
      "escribimos",
      "creamos un cuento",
      "carta",
      "invitación",
      "tarjeta",
      "vocal",
      "nombre",
      "producimos"
    ]
  },
  {
    "id": "com_arte",
    "area": "COMUNICACIÓN",
    "competencia": "Crea proyectos desde los lenguajes artísticos.",
    "estandar": "Crea proyectos artísticos al experimentar y manipular libremente diversos medios y materiales para descubrir sus propiedades expresivas. Explora los elementos básicos de los lenguajes del arte como el sonido, los colores y el movimiento. Explora sus propias ideas imaginativas que construye a partir de sus vivencias y las transforma en algo nuevo mediante el juego simbólico, el dibujo, la pintura, la construcción, la música y el movimiento creativo. Comparte espontáneamente sus experiencias y creaciones.",
    "capacidades": [
      "Explora y experimenta los lenguajes del arte.",
      "Aplica procesos creativos.",
      "Socializa sus procesos y proyectos."
    ],
    "procesos_didacticos": [
      {
        "paso": "Exploración y experimentación",
        "descripcion": "Prueba materiales, sonidos, movimientos, gestos y recursos artísticos."
      },
      {
        "paso": "Desarrollo de la propuesta creativa",
        "descripcion": "Combina recursos y desarrolla ideas propias mediante uno o más lenguajes artísticos."
      },
      {
        "paso": "Socialización",
        "descripcion": "Comparte sus procesos y producciones con otros."
      },
      {
        "paso": "Reflexión",
        "descripcion": "Comenta qué hizo, cómo lo hizo y qué descubrió."
      }
    ],
    "keywords": [
      "canciones",
      "criollas",
      "música",
      "danzamos",
      "carnaval",
      "baile",
      "pintamos",
      "dibujo",
      "decorando",
      "arte",
      "teatro",
      "dramatizamos",
      "manualidad",
      "collage",
      "colores",
      "artística"
    ]
  },
  {
    "id": "mat_cantidad",
    "area": "MATEMÁTICA",
    "competencia": "Resuelve problemas de cantidad.",
    "estandar": "Resuelve problemas referidos a relacionar objetos de su entorno según sus características perceptuales; agrupar, ordenar hasta el quinto lugar, seriar hasta 5 objetos, comparar cantidades de objetos y pesos, agregar y quitar hasta 5 elementos, realizando representaciones con su cuerpo, material concreto o dibujos. Expresa la cantidad de hasta 10 objetos, usando estrategias como el conteo. Usa cuantificadores: 'muchos', 'pocos', 'ninguno', y expresiones: 'más que', 'menos que'. Expresa el peso de los objetos 'pesa más', 'pesa menos' y el tiempo con nociones temporales como 'antes o después', 'ayer', 'hoy' o 'mañana'.",
    "capacidades": [
      "Traduce cantidades a expresiones numéricas.",
      "Comunica su comprensión sobre los números y las operaciones.",
      "Usa estrategias y procedimientos de estimación y cálculo."
    ],
    "procesos_didacticos": [
      {
        "paso": "Familiarización con el problema",
        "descripcion": "Comprende la situación y reconoce qué necesita averiguar o resolver."
      },
      {
        "paso": "Búsqueda y ejecución de estrategias",
        "descripcion": "Propone y prueba formas de resolver utilizando objetos, materiales y acciones."
      },
      {
        "paso": "Socialización de representaciones",
        "descripcion": "Muestra y explica sus procedimientos mediante material concreto, gestos, dibujos o expresiones verbales."
      },
      {
        "paso": "Reflexión y formalización",
        "descripcion": "Revisa lo realizado y reconoce las relaciones matemáticas involucradas, con mediación docente."
      },
      {
        "paso": "Planteamiento de otros problemas",
        "descripcion": "Enfrenta nuevas situaciones vinculadas con lo aprendido."
      }
    ],
    "keywords": [
      "contando",
      "colecciones",
      "cantidades",
      "menor a mayor",
      "mayor a menor",
      "número",
      "cantidad",
      "secuencias",
      "seriamos",
      "agrupamos",
      "clasificamos",
      "muchos",
      "pocos",
      "correspondencia",
      "ascendentes",
      "descendentes",
      "brocheta"
    ]
  },
  {
    "id": "mat_forma",
    "area": "MATEMÁTICA",
    "competencia": "Resuelve problemas de forma, movimiento y localización.",
    "estandar": "Resuelve problemas al relacionar los objetos del entorno con formas bidimensionales y tridimensionales. Expresa la ubicación de personas en relación a objetos en el espacio 'cerca de', 'lejos de', 'al lado de', y de desplazamientos 'hacia adelante', 'hacia atrás', 'hacia un lado', 'hacia el otro'. Así también expresa la comparación de la longitud de dos objetos: 'es más largo que', 'es más corto que'. Emplea estrategias para resolver problemas, al construir objetos con material concreto o realizar desplazamientos en el espacio.",
    "capacidades": [
      "Modela objetos con formas geométricas y sus transformaciones.",
      "Comunica su comprensión sobre las formas y relaciones geométricas.",
      "Usa estrategias y procedimientos para orientarse en el espacio."
    ],
    "procesos_didacticos": [
      {
        "paso": "Familiarización con el problema",
        "descripcion": "Comprende la situación espacial o geométrica planteada."
      },
      {
        "paso": "Búsqueda y ejecución de estrategias",
        "descripcion": "Explora, manipula, construye, se desplaza y prueba soluciones."
      },
      {
        "paso": "Socialización de representaciones",
        "descripcion": "Comunica sus procedimientos mediante movimientos, objetos, construcciones, dibujos y explicaciones."
      },
      {
        "paso": "Reflexión y formalización",
        "descripcion": "Reconoce relaciones de forma, ubicación, desplazamiento y orientación."
      },
      {
        "paso": "Planteamiento de otros problemas",
        "descripcion": "Aplica lo aprendido en nuevas situaciones espaciales."
      }
    ],
    "keywords": [
      "figuras geométricas",
      "círculo",
      "cuadrado",
      "triángulo",
      "ubicación",
      "espacio",
      "cerca",
      "lejos",
      "arriba",
      "abajo",
      "longitud",
      "tamaño",
      "desplazamiento",
      "laberinto"
    ]
  },
  {
    "id": "ps_convive",
    "area": "PERSONAL SOCIAL",
    "competencia": "Convive y participa democráticamente en la búsqueda del bien común.",
    "estandar": "Convive y participa democráticamente cuando interactúa de manera respetuosa con sus compañeros desde su propia iniciativa, cumple con sus deberes y se interesa por conocer más sobre las diferentes costumbres y características de las personas de su entorno inmediato. Participa y propone acuerdos y normas de convivencia para el bien común. Realiza acciones con otros para el buen uso de los espacios, materiales y recursos comunes.",
    "capacidades": [
      "Interactúa con todas las personas.",
      "Construye normas, y asume acuerdos y leyes.",
      "Participa en acciones que promueven el bienestar común."
    ],
    "procesos_didacticos": [
      {
        "paso": "Problematización",
        "descripcion": "Se presenta una situación cotidiana relacionada con la convivencia."
      },
      {
        "paso": "Análisis de situaciones",
        "descripcion": "Observan lo ocurrido, identifican a los involucrados y comentan posibles consecuencias."
      },
      {
        "paso": "Diálogo y reflexión",
        "descripcion": "Expresan sus ideas y escuchan las opiniones de sus compañeros."
      },
      {
        "paso": "Toma de decisiones",
        "descripcion": "Proponen soluciones y acuerdos para atender la situación."
      },
      {
        "paso": "Participación",
        "descripcion": "Ponen en práctica acciones que favorecen el bienestar común."
      }
    ],
    "keywords": [
      "inclusión",
      "importantes",
      "valiosos",
      "respeto",
      "normas",
      "acuerdos",
      "familia",
      "aniversario",
      "comunidad",
      "amigos",
      "compañeros",
      "derechos",
      "deberes",
      "convivencia",
      "celebramos",
      "compartir",
      "integración"
    ]
  },
  {
    "id": "ps_identidad",
    "area": "PERSONAL SOCIAL",
    "competencia": "Construye su identidad.",
    "estandar": "Construye su identidad al tomar conciencia de los aspectos que lo hacen único. Se identifica en algunas de sus características físicas, así como sus cualidades e intereses, gustos y preferencias. Se siente miembro de su familia y del grupo de aula al que pertenece. Practica hábitos saludables reconociendo que son importantes para él. Actúa de manera autónoma en las actividades que realiza y es capaz de tomar decisiones, desde sus posibilidades y considerando a los demás. Expresa sus emociones e identifica el motivo que las originan. Busca y acepta la compañía de un adulto significativo ante situaciones que lo hacen sentir vulnerable, inseguro, con ira, triste o alegre.",
    "capacidades": [
      "Se valora a sí mismo.",
      "Autorregula sus emociones."
    ],
    "procesos_didacticos": [
      {
        "paso": "Vivencia de experiencias",
        "descripcion": "Participan en situaciones que les permiten conocerse y reconocerse."
      },
      {
        "paso": "Reconocimiento de sí mismos",
        "descripcion": "Identifican características, cualidades, gustos, preferencias y posibilidades."
      },
      {
        "paso": "Expresión de emociones",
        "descripcion": "Comunican lo que sienten y reconocen progresivamente las emociones de los demás."
      },
      {
        "paso": "Valoración personal",
        "descripcion": "Reconocen sus fortalezas y aquello que pueden seguir desarrollando."
      },
      {
        "paso": "Reflexión",
        "descripcion": "Comentan cómo se sienten y cómo sus acciones influyen en sí mismos y en los demás."
      }
    ],
    "keywords": [
      "emociones",
      "identidad",
      "soy único",
      "autoestima",
      "hábitos",
      "higiene",
      "alimentos",
      "lonchera",
      "cuerpo",
      "cuidamos",
      "gustos",
      "preferencias",
      "mini chef"
    ]
  },
  {
    "id": "ps_religion",
    "area": "PERSONAL SOCIAL",
    "competencia": "Construye su identidad como persona humana, amada por Dios, digna, libre y trascendente, comprendiendo la doctrina de su propia religión, abierto al diálogo con las que le son cercanas.",
    "estandar": "Realiza acciones por propia iniciativa para agradecer el amor que recibe de su familia y de su entorno. Participa de acciones que muestren su solidaridad y generosidad hacia su prójimo como muestra del amor que recibe de Dios.",
    "capacidades": [
      "Conoce a Dios y asume su identidad religiosa y espiritual como persona digna, libre y trascendente.",
      "Cultiva y valora las manifestaciones religiosas de su entorno argumentando su fe de manera comprensible y respetuosa."
    ],
    "procesos_didacticos": [
      {
        "paso": "Observación de situaciones",
        "descripcion": "De la vida cotidiana relacionadas con el amor, el cuidado y la solidaridad."
      },
      {
        "paso": "Escucha y comprensión de relatos bíblicos",
        "descripcion": "Y otras narraciones propias de la experiencia religiosa."
      },
      {
        "paso": "Reflexión",
        "descripcion": "Sobre el amor de Dios y su relación con la vida cotidiana."
      },
      {
        "paso": "Expresión",
        "descripcion": "De experiencias, sentimientos y preguntas vinculadas con su vivencia espiritual."
      },
      {
        "paso": "Vivencia de valores",
        "descripcion": "Mediante acciones de amor, respeto, ayuda y solidaridad."
      }
    ],
    "keywords": [
      "dios",
      "jesus",
      "jesús",
      "navidad",
      "oración",
      "oracion",
      "relato bíblico",
      "biblia",
      "solidaridad",
      "amor",
      "bendición",
      "gracias",
      "fe",
      "religión",
      "religion"
    ]
  },
  {
    "id": "psico_motricidad",
    "area": "PSICOMOTRIZ",
    "competencia": "Se desenvuelve de manera autónoma a través de su motricidad.",
    "estandar": "Se desenvuelve de manera autónoma a través de su motricidad cuando explora y descubre su lado dominante y sus posibilidades de movimiento por propia iniciativa en situaciones cotidianas. Realiza acciones motrices básicas en las que coordina movimientos para desplazarse con seguridad y utiliza objetos con precisión, orientándose y regulando sus acciones en relación a estos, a las personas, el espacio y el tiempo. Expresa corporalmente sus sensaciones, emociones y sentimientos a través del tono, gesto, posturas, ritmo y movimiento en situaciones de juego.",
    "capacidades": [
      "Comprende su cuerpo.",
      "Se expresa corporalmente."
    ],
    "procesos_didacticos": [
      {
        "paso": "Asamblea",
        "descripcion": "Diálogo inicial, presentación de materiales y construcción de acuerdos de cuidado."
      },
      {
        "paso": "Expresividad motriz",
        "descripcion": "Movimiento libre y exploración de las posibilidades del cuerpo."
      },
      {
        "paso": "Desarrollo de la actividad motriz",
        "descripcion": "Experiencias de desplazamiento, equilibrio, coordinación, saltos, giros y manipulación."
      },
      {
        "paso": "Relajación",
        "descripcion": "Respiración, descanso y recuperación progresiva de la calma."
      },
      {
        "paso": "Expresión gráfico-plástica",
        "descripcion": "Representación de lo vivido mediante dibujos, modelado u otras formas expresivas, cuando corresponda."
      },
      {
        "paso": "Cierre",
        "descripcion": "Verbalización de la experiencia y reflexión sobre los movimientos, retos y descubrimientos."
      }
    ],
    "keywords": [
      "motricidad",
      "psicomotriz",
      "movimiento",
      "cuerpo",
      "correr",
      "saltar",
      "equilibrio",
      "coordinación",
      "ritmo",
      "velocidad",
      "circuitos",
      "pelotas",
      "aros"
    ]
  },
  {
    "id": "cyt_indaga",
    "area": "CIENCIA Y TECNOLOGÍA",
    "competencia": "Indaga mediante métodos científicos para construir sus conocimientos.",
    "estandar": "Explora los objetos, el espacio y hechos que acontecen en su entorno, hace preguntas con base en su curiosidad, propone posibles respuestas, obtiene información al observar, manipular y describir; compara aspectos del objeto o fenómeno para comprobar la respuesta y expresa en forma oral o gráfica lo que hizo y aprendió.",
    "capacidades": [
      "Problematiza situaciones para hacer indagación.",
      "Diseña estrategias para hacer indagación.",
      "Genera y registra datos o información.",
      "Analiza datos e información.",
      "Evalúa y comunica el proceso y resultado de su indagación."
    ],
    "procesos_didacticos": [
      {
        "paso": "Problematización",
        "descripcion": "Observa un hecho o fenómeno y plantea preguntas que pueden investigarse."
      },
      {
        "paso": "Planteamiento de hipótesis",
        "descripcion": "Expresa posibles respuestas o explicaciones a sus preguntas."
      },
      {
        "paso": "Elaboración del plan de acción",
        "descripcion": "Propone qué hará, qué materiales utilizará y cómo recogerá información."
      },
      {
        "paso": "Recojo y registro de datos",
        "descripcion": "Observa, explora, manipula, experimenta y registra sus hallazgos mediante dibujos, marcas, fotografías u otros recursos."
      },
      {
        "paso": "Análisis de resultados",
        "descripcion": "Compara la información obtenida y revisa sus ideas iniciales."
      },
      {
        "paso": "Estructuración del saber construido",
        "descripcion": "Construye explicaciones sencillas basadas en lo observado y registrado."
      },
      {
        "paso": "Evaluación y comunicación",
        "descripcion": "Comunica sus descubrimientos y comenta qué hizo y qué aprendió."
      }
    ],
    "keywords": [
      "experimento",
      "planta",
      "animales",
      "naturaleza",
      "agua",
      "mezcla",
      "indaga",
      "exploramos",
      "ciencia",
      "medio ambiente",
      "reciclaje",
      "frutas",
      "semillas"
    ]
  }
];

const COMPETENCIAS_SUMMARY = [
  {
    "id": "com_oral",
    "area": "COMUNICACIÓN",
    "competencia": "Se comunica oralmente en su lengua materna.",
    "procesos_didacticos": [
      "Antes del discurso",
      "Durante el discurso",
      "Después del discurso"
    ]
  },
  {
    "id": "com_lee",
    "area": "COMUNICACIÓN",
    "competencia": "Lee diversos tipos de textos escritos en su lengua materna.",
    "procesos_didacticos": [
      "Antes de la lectura",
      "Durante la lectura",
      "Después de la lectura"
    ]
  },
  {
    "id": "com_escribe",
    "area": "COMUNICACIÓN",
    "competencia": "Escribe diversos tipos de textos en su lengua materna.",
    "procesos_didacticos": [
      "Planificación",
      "Textualización",
      "Revisión"
    ]
  },
  {
    "id": "com_arte",
    "area": "COMUNICACIÓN",
    "competencia": "Crea proyectos desde los lenguajes artísticos.",
    "procesos_didacticos": [
      "Exploración y experimentación",
      "Desarrollo de la propuesta creativa",
      "Socialización",
      "Reflexión"
    ]
  },
  {
    "id": "mat_cantidad",
    "area": "MATEMÁTICA",
    "competencia": "Resuelve problemas de cantidad.",
    "procesos_didacticos": [
      "Familiarización con el problema",
      "Búsqueda y ejecución de estrategias",
      "Socialización de representaciones",
      "Reflexión y formalización",
      "Planteamiento de otros problemas"
    ]
  },
  {
    "id": "mat_forma",
    "area": "MATEMÁTICA",
    "competencia": "Resuelve problemas de forma, movimiento y localización.",
    "procesos_didacticos": [
      "Familiarización con el problema",
      "Búsqueda y ejecución de estrategias",
      "Socialización de representaciones",
      "Reflexión y formalización",
      "Planteamiento de otros problemas"
    ]
  },
  {
    "id": "ps_convive",
    "area": "PERSONAL SOCIAL",
    "competencia": "Convive y participa democráticamente en la búsqueda del bien común.",
    "procesos_didacticos": [
      "Problematización",
      "Análisis de situaciones",
      "Diálogo y reflexión",
      "Toma de decisiones",
      "Participación"
    ]
  },
  {
    "id": "ps_identidad",
    "area": "PERSONAL SOCIAL",
    "competencia": "Construye su identidad.",
    "procesos_didacticos": [
      "Vivencia de experiencias",
      "Reconocimiento de sí mismos",
      "Expresión de emociones",
      "Valoración personal",
      "Reflexión"
    ]
  },
  {
    "id": "ps_religion",
    "area": "PERSONAL SOCIAL",
    "competencia": "Construye su identidad como persona humana, amada por Dios, digna, libre y trascendente, comprendiendo la doctrina de su propia religión, abierto al diálogo con las que le son cercanas.",
    "procesos_didacticos": [
      "Observación de situaciones",
      "Escucha y comprensión de relatos bíblicos",
      "Reflexión",
      "Expresión",
      "Vivencia de valores"
    ]
  },
  {
    "id": "psico_motricidad",
    "area": "PSICOMOTRIZ",
    "competencia": "Se desenvuelve de manera autónoma a través de su motricidad.",
    "procesos_didacticos": [
      "Asamblea",
      "Expresividad motriz",
      "Desarrollo de la actividad motriz",
      "Relajación",
      "Expresión gráfico-plástica",
      "Cierre"
    ]
  },
  {
    "id": "cyt_indaga",
    "area": "CIENCIA Y TECNOLOGÍA",
    "competencia": "Indaga mediante métodos científicos para construir sus conocimientos.",
    "procesos_didacticos": [
      "Problematización",
      "Planteamiento de hipótesis",
      "Elaboración del plan de acción",
      "Recojo y registro de datos",
      "Análisis de resultados",
      "Estructuración del saber construido",
      "Evaluación y comunicación"
    ]
  }
];

const DEFAULT_TEMPLATE_PARSED = {
  "datos": {
    "numero_eda": "10",
    "nombre_proyecto": "TODOS JUNTOS APRENDEMOS Y CELEBRAMOS",
    "duracion": "DEL 12 DE OCTUBRE AL 6 DE NOVIEMBRE. (4 Semanas)",
    "edad_seccion": "4 AÑOS - AULA BLANCA",
    "docente": "LIDIA ROMERO FRANCISCO",
    "directora": "CELIA CONDOR ORTIZ"
  },
  "situacion_significativa": "En el aula blanca de 4 años, durante las actividades cotidianas, los niños y las niñas han observado afiches, compartido cuentos y participado en experiencias que les permiten expresar sus ideas, escuchar a sus compañeros y aprender juntos. Asimismo, al interactuar en los diferentes espacios del aula, se presentan oportunidades para fortalecer el respeto, la inclusión y la convivencia, reconociendo que cada compañero tiene características y habilidades propias. Ante la proximidad de la Semana de la Inclusión y el aniversario de la institución educativa, surge el interés por conocer qué comunican los afiches, cómo pueden participar en las celebraciones y de qué manera pueden demostrar respeto y brindar las mismas oportunidades a todos. También se propone que creen y narren sus propios cuentos, formen palabras de dos sílabas mediante juegos orales, imágenes y palmadas, y realicen secuencias ascendentes y descendentes utilizando material concreto.\n\nFrente a estas experiencias, se plantean los siguientes retos: ¿Qué nos comunica un afiche? ¿Cómo pueden incluir y respetar a todos sus compañeros? ¿Qué actividades realizarán para celebrar el aniversario de la institución educativa? ¿Cómo pueden crear y contar sus propios cuentos? ¿Cómo pueden formar palabras mediante juegos de sílabas? ¿Cómo pueden ordenar cantidades de menor a mayor y de mayor a menor?\n\nA partir de estas preguntas, los niños y las niñas participarán en experiencias significativas que favorecerán la comprensión de textos, la expresión oral, la creatividad, la convivencia y el pensamiento matemático, respetando sus ritmos y formas de aprendizaje",
  "proyeccion": [
    {
      "id": "s1_d1",
      "semana": 1,
      "dia_idx": 0,
      "fecha": "LUNES 12",
      "titulo": "Iniciamos nuestro proyecto",
      "taller": "jugamos con las figuras geométricas"
    },
    {
      "id": "s1_d2",
      "semana": 1,
      "dia_idx": 1,
      "fecha": "MARTES 13",
      "titulo": "Observamos imágenes",
      "taller": "El Rocío Mágico de Colores"
    },
    {
      "id": "s1_d3",
      "semana": 1,
      "dia_idx": 2,
      "fecha": "MIÉRCOLES 14",
      "titulo": "Observamos y leemos un afiche",
      "taller": "vocal A"
    },
    {
      "id": "s1_d4",
      "semana": 1,
      "dia_idx": 3,
      "fecha": "JUEVES 15",
      "titulo": "¿Qué nos comunica el afiche?",
      "taller": "vocal E"
    },
    {
      "id": "s1_d5",
      "semana": 1,
      "dia_idx": 4,
      "fecha": "VIERNES 16",
      "titulo": "Jugamos con palabras con imágenes y palmadas",
      "taller": "decorando mi dibujo"
    },
    {
      "id": "s2_d1",
      "semana": 2,
      "dia_idx": 0,
      "fecha": "LUNES 19",
      "titulo": "Todos somos importantes y valiosos",
      "taller": "leemos un afiche sobre la inclusión"
    },
    {
      "id": "s2_d2",
      "semana": 2,
      "dia_idx": 1,
      "fecha": "MARTES 20",
      "titulo": "Observamos un video sobre la inclusión junto a nuestra familia",
      "taller": "Participación de padres de familia"
    },
    {
      "id": "s2_d3",
      "semana": 2,
      "dia_idx": 2,
      "fecha": "MIÉRCOLES 21",
      "titulo": "Jugamos contando colecciones de objetos",
      "taller": "Reflexionamos sobre la inclusión"
    },
    {
      "id": "s2_d4",
      "semana": 2,
      "dia_idx": 3,
      "fecha": "JUEVES 22",
      "titulo": "Ordenamos cantidades de menor a mayor",
      "taller": "Escuchamos un cuento inclusivo"
    },
    {
      "id": "s2_d5",
      "semana": 2,
      "dia_idx": 4,
      "fecha": "VIERNES 23",
      "titulo": "Relacionamos cantidad y número mediante juegos",
      "taller": "Participamos en juegos de inclusión"
    },
    {
      "id": "s3_d1",
      "semana": 3,
      "dia_idx": 0,
      "fecha": "LUNES 26",
      "titulo": "Ordenamos cantidades de mayor a menor",
      "taller": "pasacalle de sombrillas por aniversario"
    },
    {
      "id": "s3_d2",
      "semana": 3,
      "dia_idx": 1,
      "fecha": "MARTES 27",
      "titulo": "Construimos secuencias con material concreto",
      "taller": "Participamos en juegos de integración por aniversario"
    },
    {
      "id": "s3_d3",
      "semana": 3,
      "dia_idx": 2,
      "fecha": "MIÉRCOLES 28",
      "titulo": "Preparamos brocheta de frutas",
      "taller": "Mini chef"
    },
    {
      "id": "s3_d4",
      "semana": 3,
      "dia_idx": 3,
      "fecha": "JUEVES 29",
      "titulo": "Escuchamos y disfrutamos canciones criollas",
      "taller": "lonchera festiva"
    },
    {
      "id": "s3_d5",
      "semana": 3,
      "dia_idx": 4,
      "fecha": "VIERNES 30",
      "titulo": "Danzamos el carnaval de Cuchumbaya",
      "taller": "Presentación artística"
    },
    {
      "id": "s4_d1",
      "semana": 4,
      "dia_idx": 0,
      "fecha": "LUNES 2",
      "titulo": "Comprendemos un cuento",
      "taller": "Realizamos secuencias ascendentes"
    },
    {
      "id": "s4_d2",
      "semana": 4,
      "dia_idx": 1,
      "fecha": "MARTES 3",
      "titulo": "Ordenamos imágenes para reconstruir una historia",
      "taller": "Realizamos secuencias descendentes"
    },
    {
      "id": "s4_d3",
      "semana": 4,
      "dia_idx": 2,
      "fecha": "MIÉRCOLES 4",
      "titulo": "Creamos un cuento colectivo a partir de nuestras experiencias",
      "taller": "correspondencia cantidad-objeto"
    },
    {
      "id": "s4_d4",
      "semana": 4,
      "dia_idx": 3,
      "fecha": "JUEVES 5",
      "titulo": "Jugamos con imágenes y palmadas",
      "taller": "Seriamos objetos según tamaño y cantidad"
    },
    {
      "id": "s4_d5",
      "semana": 4,
      "dia_idx": 4,
      "fecha": "VIERNES 6",
      "titulo": "Presentamos nuestro cuento y compartimos lo aprendido",
      "taller": "Juegos matemáticos integradores"
    }
  ],
  "filename": "EDA TODOS JUNTOS APRENDEMOS Y CELEBRAMOS.docx"
};

const COMP_TEMPLATES = {
  "com_oral": [
    {
      "prop": "Que los niños y las niñas expresen espontáneamente sus ideas, saberes y experiencias sobre «__TITULO__», dialogando en asamblea y escuchando con atención a sus compañeros en el marco del proyecto «__PROYECTO__».",
      "des": "Expresa sus ideas, emociones y vivencias utilizando palabras de uso frecuente, gestos y movimientos (__EDAD__) al interactuar con sus pares y la docente durante «__TITULO__».",
      "crit": [
        "Expresa oralmente sus ideas y experiencias relacionadas con «__TITULO__».",
        "Escucha con atención a sus compañeros esperando su turno para hablar.",
        "Participa activamente en los juegos verbales o diálogos propuestos."
      ],
      "evid": "Participación oral en asamblea, juegos verbales (palmadas/diálogos) y dibujo sobre «__TITULO__».",
      "preg": "¿Qué queremos descubrir y compartir hoy en «__TITULO__»?",
      "act": "Antes del discurso: Se ubican en asamblea, acuerdan normas de escucha y se preparan para conversar sobre «__TITULO__».\nDurante el discurso: Expresan sus ideas, vivencias y respuestas sobre «__TITULO__» usando gestos y vocabulario cotidiano, escuchando a sus compañeros.\nDespués del discurso: Dialogan sobre lo escuchado, rescatan las ideas principales y representan lo conversado con un dibujo.",
      "rec": [
        "Caja sorpresa decorada",
        "Tarjetas léxicas e imágenes grandes a color",
        "Papelote organizador y plumones",
        "Hojas de aplicación, colores y plastilina"
      ]
    },
    {
      "prop": "Que los niños y las niñas participen en conversaciones, rimas o juegos verbales sobre «__TITULO__», utilizando gestos, entonación adecuada y vocabulario cotidiano para comunicar sus propuestas en el marco del proyecto «__PROYECTO__».",
      "des": "Participa en conversaciones o escucha relatos, rimas y adivinanzas (__EDAD__), formulando preguntas o respondiendo en forma pertinente a lo que le dicen durante «__TITULO__».",
      "crit": [
        "Comunica sus ideas con claridad apoyándose en gestos y movimientos en «__TITULO__».",
        "Responde y formula preguntas sencillas manteniendo el hilo del tema.",
        "Disfruta de los juegos de expresión oral respetando la palabra de sus amigos."
      ],
      "evid": "Expresión oral con el 'Micrófono Mágico', registro de aportes en papelote y dibujo creativo de «__TITULO__».",
      "preg": "¿Cómo podemos expresar nuestras ideas sobre «__TITULO__» escuchando con respeto a los demás?",
      "act": "Antes del discurso: Observan láminas o el material disparador de «__TITULO__» y recuerdan esperar su turno para hablar.\nDurante el discurso: Participan activamente en diálogos, rimas o juegos verbales manteniendo el tema.\nDespués del discurso: Comentan qué idea les gustó más y comparten su registro gráfico en grupo.",
      "rec": [
        "Micrófono mágico decorado y ruleta de imágenes",
        "Cojines para asamblea y pizarra acrílica",
        "Papelotes, plumones de colores y tarjetas ilustradas",
        "Hojas bond y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas narren y compartan sus vivencias, opiniones y propuestas en torno a «__TITULO__», fortaleciendo su seguridad comunicativa y escucha empática en el marco del proyecto «__PROYECTO__».",
      "des": "Desarrolla sus ideas manteniéndose por lo general en el tema y utiliza vocabulario de uso frecuente (__EDAD__) para interactuar con sus compañeros y docente en «__TITULO__».",
      "crit": [
        "Narra o comenta hechos y propuestas sobre «__TITULO__» con espontaneidad.",
        "Utiliza recursos no verbales (sonrisas, gestos, ademanes) al expresarse.",
        "Opina sobre lo que más le gustó de las ideas compartidas en el aula."
      ],
      "evid": "Mesa redonda infantil, lluvia de ideas en mural y representación gráfica sobre «__TITULO__».",
      "preg": "¿Qué pasaría si todos participamos con nuestras propuestas en «__TITULO__»?",
      "act": "Antes del discurso: Activan sus saberes y preparan su voz e ideas para compartir en «__TITULO__».\nDurante el discurso: Narran o responden preguntas sobre «{t}» en un clima de respeto y confianza.\nDespués del discurso: Sintetizan juntos los aportes en un papelote y valoran lo aprendido.",
      "rec": [
        "Peluche viajero y bolso con tarjetas preguntonas",
        "Ovillo de lana de color para la dinámica de diálogo",
        "Papelotes, limpiatipo y plumones gruesos",
        "Hojas de colores, crayolas y témperas"
      ]
    },
    {
      "prop": "Que los niños y las niñas desarrollen su expresión oral y conciencia fonológica jugando con palabras, canciones, adivinanzas y diálogos sobre «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Recupera información explícita de un texto oral y se expresa espontáneamente a partir de sus saberes previos (__EDAD__) durante la experiencia «__TITULO__».",
      "crit": [
        "Identifica sonidos, palabras o mensajes orales trabajados en «__TITULO__».",
        "Se expresa con pronunciación entendible y entusiasmo frente al grupo.",
        "Interviene pertinentemente en los diálogos respetando los acuerdos del salón."
      ],
      "evid": "Juegos verbales rítmicos, diálogo grupal y ficha ilustrada sobre «__TITULO__».",
      "preg": "¿De qué manera nos organizaremos para dialogar y aprender juntos en «__TITULO__»?",
      "act": "Antes del discurso: Acuerdan el propósito de la conversación y observan pistas visuales de «__TITULO__».\nDurante el discurso: Intervienen con claridad y entusiasmo apoyándose en recursos no verbales.\nDespués del discurso: Recuerdan lo más importante del intercambio oral y lo plasman creativamente.",
      "rec": [
        "Televisor didáctico de cartón y rollo de láminas",
        "Tarjetas de vocabulario e instrumentos de percusión",
        "Papelote de registro y plumones",
        "Hojas bond, crayolas y stickers"
      ]
    }
  ],
  "com_lee": [
    {
      "prop": "Que los niños y las niñas observen ilustraciones, anticipen de qué trata el texto y comprendan su mensaje durante la actividad «__TITULO__», expresando sus ideas y preferencias en el marco del proyecto «__PROYECTO__».",
      "des": "Identifica características de personas, personajes u objetos a partir de las ilustraciones y símbolos que observa (__EDAD__) en «__TITULO__», formulando predicciones sencillas y comentando lo que comprendió.",
      "crit": [
        "Observa con atención las imágenes e indicios del texto trabajado en «__TITULO__».",
        "Formula hipótesis sobre el contenido y responde preguntas sencillas de comprensión.",
        "Expresa con sus palabras qué le gustó o qué mensaje descubrió."
      ],
      "evid": "Participación oral en la lectura de imágenes, predicciones registradas en papelote y dibujo sobre «__TITULO__».",
      "preg": "¿Qué pistas nos dan las imágenes y palabras para descubrir el mensaje de «__TITULO__»?",
      "act": "Antes de la lectura: Observan la portada e imágenes de «__TITULO__» y formulan predicciones sobre de qué tratará.\nDurante la lectura: Escuchan y siguen la lectura expresiva con pausas para comentar escenas e hipótesis.\nDespués de la lectura: Responden preguntas de comprensión, ordenan la secuencia y dibujan lo más importante.",
      "rec": [
        "Sobre gigante motivador y pañuelo de colores",
        "Afiche, cuento ilustrado o láminas grandes de lectura",
        "Papelote para registro de hipótesis",
        "Hojas de dibujo, colores y témperas"
      ]
    },
    {
      "prop": "Que los niños y las niñas reconstruyan la secuencia de una historia o texto ilustrado sobre «__TITULO__», realizando inferencias sencillas y opinando sobre las acciones de los personajes en el marco del proyecto «__PROYECTO__».",
      "des": "Dice de qué tratará, cómo continuará o cómo terminará el texto a partir de las ilustraciones (__EDAD__) que observa antes y durante la lectura de «__TITULO__».",
      "crit": [
        "Ordena secuencialmente las escenas o imágenes del texto leído en «__TITULO__».",
        "Infiere emociones o motivos de los personajes a partir de las ilustraciones.",
        "Opina espontáneamente sobre lo que más le impactó del texto."
      ],
      "evid": "Secuencia de tarjetas ilustradas ordenadas en equipo y representación del personaje favorito de «__TITULO__».",
      "preg": "¿Qué creen que sucederá en «__TITULO__» y cómo podemos comprobar nuestras ideas al leer?",
      "act": "Antes de la lectura: Identifican pistas visuales, títulos y personajes de «__TITULO__» anticipando su contenido.\nDurante la lectura: Participan en la lectura compartida señalando imágenes y gestos clave.\nDespués de la lectura: Reconstruyen la historia con sus propias palabras y expresan qué mensaje les dejó.",
      "rec": [
        "Teatrino Kamishibai y campanita musical",
        "Láminas secuenciales grandes de la lectura",
        "Tarjetas de secuencia por equipos",
        "Crayolas, hojas bond y limpiatipo"
      ]
    },
    {
      "prop": "Que los niños y las niñas interpreten íconos, carteles, recetas o pictogramas presentes en «__TITULO__», descubriendo que los textos e imágenes transmiten mensajes útiles para nuestra vida diaria en el marco del proyecto «__PROYECTO__».",
      "des": "Demuestra comprensión de las ilustraciones y de algunos símbolos o palabras conocidas (__EDAD__) al explorar el texto iconoverbal de «__TITULO__».",
      "crit": [
        "Relaciona las imágenes y pictogramas con las palabras clave en «__TITULO__».",
        "Identifica información explícita (qué dice, quién aparece, qué pasos seguir).",
        "Participa con entusiasmo en el juego de lectura compartida."
      ],
      "evid": "Lectura colectiva de pictogramas/afiche y elaboración de un marcador o ficha gráfica sobre «__TITULO__».",
      "preg": "¿Quiénes serán los protagonistas y qué nos querrá enseñar «__TITULO__»?",
      "act": "Antes de la lectura: Activan sus experiencias previas observando ilustraciones grandes de «__TITULO__».\nDurante la lectura: Acompañan el relato con entonación y verifican si sus predicciones se cumplieron.\nDespués de la lectura: Elaboran un dibujo o secuencia gráfica del texto leído y la comparten.",
      "rec": [
        "Bolso de cartero y pergamino con cintas",
        "Papelote con texto iconoverbal (pictogramas)",
        "Tarjetas léxicas e imágenes desglosables",
        "Plumones, hojas bond y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas disfruten de la lectura placentera en «__TITULO__», identificando información explícita y conectando el relato con sus propias vivencias familiares y de aula en el marco del proyecto «__PROYECTO__».",
      "des": "Expresa sus gustos y preferencias en relación con los textos leídos (__EDAD__) en «__TITULO__», a partir de su propia experiencia y de las ilustraciones observadas.",
      "crit": [
        "Reconoce personajes, lugares y hechos principales en «__TITULO__».",
        "Relaciona lo leído con situaciones que ha vivido en casa o en el jardín.",
        "Escucha atentamente la lectura respetando los turnos de comentario."
      ],
      "evid": "Diálogo literario en alfombra y modelado/dibujo sobre la enseñanza de «__TITULO__».",
      "preg": "¿Cómo podremos entender y contar con nuestras propias palabras lo que dice «__TITULO__»?",
      "act": "Antes de la lectura: Exploran siluetas y tarjetas de «__TITULO__» conversando sobre lo que creen que ocurrirá.\nDurante la lectura: Leen junto a la docente el texto iconoverbal haciendo preguntas sencillas.\nDespués de la lectura: Opinan sobre los personajes y representan la escena favorita en papel.",
      "rec": [
        "Alfombra, cojines y lupa gigante de cartón",
        "Dado preguntón de comprensión lectora",
        "Texto ilustrado o álbum de imágenes en gran formato",
        "Hojas de colores, témperas y pinceles"
      ]
    }
  ],
  "com_escribe": [
    {
      "prop": "Que los niños y las niñas expresen sus ideas creativas y produzcan textos a su manera (dibujos, trazos o grafismos) en la sesión «__TITULO__», compartiendo el significado de su creación en el marco del proyecto «__PROYECTO__».",
      "des": "Escribe por propia iniciativa y a su manera (__EDAD__) utilizando trazos, grafismos o dibujos para comunicar ideas y vivencias durante «__TITULO__», dictando a la docente lo que desea transmitir.",
      "crit": [
        "Propone ideas de forma oral para la creación colectiva o individual en «__TITULO__».",
        "Utiliza dibujos, trazos o grafismos espontáneos según su nivel de escritura.",
        "Comenta a la docente y compañeros qué quiso comunicar en su producción."
      ],
      "evid": "Producción gráfica/escrita espontánea y texto dictado a la docente durante «__TITULO__».",
      "preg": "¿Qué necesitamos planificar y escribir para que todos comprendan nuestro mensaje en «__TITULO__»?",
      "act": "Planificación: Acuerdan qué van a escribir en «__TITULO__», para quién está dirigido y qué desean comunicar.\nTextualización: Dictan sus ideas a la docente y escriben según su nivel de escritura usando trazos, grafismos, letras móviles y dibujos.\nRevisión: Leen juntos el texto producido, verifican si se entiende su mensaje, lo mejoran y lo comparten.",
      "rec": [
        "Títere motivador y tarjetas de secuencias",
        "Papelotes, plumones gruesos y limpiatipo",
        "Hojas de colores, crayolas y lápices gruesos",
        "Mural exhibidor del aula"
      ]
    },
    {
      "prop": "Que los niños y las niñas planifiquen y elaboren un mensaje, cartel o tarjeta creativa en «__TITULO__», utilizando sus propios grafismos, letras conocidas y dibujos con un propósito comunicativo en el marco del proyecto «__PROYECTO__».",
      "des": "Desarrolla sus ideas en torno a un tema con la intención de transmitir un mensaje o emoción (__EDAD__) en «__TITULO__», siguiendo la linealidad y direccionalidad de la escritura a su manera.",
      "crit": [
        "Participa en la planificación del texto (destinatario y mensaje) en «__TITULO__».",
        "Escribe a su manera combinando trazos, letras de su nombre o dibujos.",
        "Revisa su producción con ayuda de la docente y la decora con creatividad."
      ],
      "evid": "Tarjeta, cartel o nota elaborada con escritura espontánea y firma con su nombre en «__TITULO__».",
      "preg": "¿Para quién escribiremos hoy en «__TITULO__» y cómo expresaremos nuestras ideas?",
      "act": "Planificación: Organizan en un cuadro sencillo el propósito y destinatario del texto de «__TITULO__».\nTextualización: Producen su texto con acompañamiento docente, respetando su escritura espontánea y creatividad.\nRevisión: Escuchan la lectura de lo escrito, agregan detalles si es necesario y firman con su nombre.",
      "rec": [
        "Buzón decorado y sobres de colores",
        "Cuadro planificador en papelote",
        "Tarjetas con letras móviles y carteles de nombres",
        "Cartulinas, plumones, crayolas y sellos infantiles"
      ]
    },
    {
      "prop": "Que los niños y las niñas creen colectivamente una historia o texto ilustrado en «__TITULO__», dictando sus ideas a la docente y plasmando sus propios trazos y dibujos en el marco del proyecto «__PROYECTO__».",
      "des": "Adecúa el texto a la situación comunicativa considerando el propósito (__EDAD__) al participar en la creación de «__TITULO__» mediante el dictado al adulto y la escritura espontánea.",
      "crit": [
        "Aporta ideas coherentes con el tema durante la creación de «__TITULO__».",
        "Realiza trazos, grafías o dibujos para representar su parte del texto.",
        "Participa en la lectura final y revisión del texto creado en grupo."
      ],
      "evid": "Libro o mural colectivo ilustrado y escrito por los niños sobre «__TITULO__».",
      "preg": "¿Cómo podemos organizar nuestros trazos, dibujos y palabras para crear «__TITULO__»?",
      "act": "Planificación: Dialogan sobre los elementos e ideas que incluirá «__TITULO__» antes de empezar.\nTextualización: Elaboran el mensaje mediante dictado colectivo y producción individual con apoyo visual.\nRevisión: Revisan en grupo sus producciones, decoran la versión final y la colocan en el mural.",
      "rec": [
        "Cubo cuentacuentos con imágenes en cada cara",
        "Papelotes, plumones y cinta decorativa",
        "Hojas bond, lápices triangulares y acuarelas",
        "Tapas de cartulina para encuadernar el libro del aula"
      ]
    },
    {
      "prop": "Que los niños y las niñas exploren las letras, vocales o palabras significativas de su entorno y las reproduzcan lúdicamente con trazos, modelado y escritura espontánea en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Escribe a partir de sus hipótesis de escritura (__EDAD__) explorando la forma y direccionalidad de trazos y letras conocidas durante la sesión «__TITULO__».",
      "crit": [
        "Explora la forma y el trazo de letras o palabras significativas en «__TITULO__».",
        "Escribe a su manera utilizando diversos soportes (bandejas sensoriales, pizarra, papel).",
        "Explica con entusiasmo qué escribió o dibujó en su producción."
      ],
      "evid": "Trazos sensoriales en bandejas, armado con letras móviles y ficha de escritura espontánea de «__TITULO__».",
      "preg": "¿Qué debería decir nuestro texto de «__TITULO__» para que quede claro y bonito?",
      "act": "Planificación: Definen el tema, mensaje y forma de presentación para «__TITULO__».\nTextualización: Escriben a su manera acompañando sus ideas con dibujos expresivos.\nRevisión: Comparten lo que escribieron para comprobar si comunica lo que deseaban decir.",
      "rec": [
        "Maleta con letras en relieve y tarjetas léxicas",
        "Bandejas sensoriales con sémola o arena de colores",
        "Letras móviles, hojas bond, papel crepé y goma",
        "Crayolas y plumones gruesos"
      ]
    }
  ],
  "com_arte": [
    {
      "prop": "Que los niños y las niñas disfruten, exploren diversos lenguajes artísticos (música, danza o plástica) y expresen sus emociones libremente a través de «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Explora por iniciativa propia diversos materiales, sonidos y movimientos (__EDAD__) en «__TITULO__», representando sus vivencias con alegría y socializando lo que realizó.",
      "crit": [
        "Explora libremente ritmos, movimientos o materiales artísticos durante «__TITULO__».",
        "Expresa sus emociones y creatividad con espontaneidad y disfrute.",
        "Comparte y valora su participación y la de sus compañeros."
      ],
      "evid": "Expresión artística vivencial (danza, canto o producción plástica) realizada en «__TITULO__».",
      "preg": "¿Qué materiales, sonidos o movimientos podemos explorar para crear nuestra propia obra en «__TITULO__»?",
      "act": "Exploración y experimentación: Exploran libremente los materiales, colores, sonidos o movimientos propuestos para «__TITULO__».\nDesarrollo de la propuesta creativa: Crean su producción artística individual o grupal inspirada en «__TITULO__».\nSocialización: Muestran sus creaciones en el mural o ronda, comentando qué hicieron.\nReflexión: Dialogan sobre cómo se sintieron al crear y qué materiales les gustó más usar.",
      "rec": [
        "Equipo de sonido y pistas musicales seleccionadas",
        "Pañuelos de colores, cintas o instrumentos rítmicos",
        "Materiales gráfico-plásticos variados",
        "Espacio amplio y despejado del aula"
      ]
    },
    {
      "prop": "Que los niños y las niñas experimenten con técnicas gráfico-plásticas, colores y texturas para crear una obra artística original durante «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Transforma diversos materiales del entorno mediante el dibujo, la pintura, el collage o el modelado (__EDAD__) en «__TITULO__», comentando espontáneamente cómo elaboró su creación.",
      "crit": [
        "Experimenta combinando colores, texturas y materiales durante «__TITULO__».",
        "Aplica su imaginación para diseñar y decorar su proyecto artístico.",
        "Explica a sus compañeros qué materiales usó y qué representa su obra."
      ],
      "evid": "Creación plástica (pintura, collage o modelado) exhibida en la galería artística de «__TITULO__».",
      "preg": "¿Cómo expresaremos nuestras ideas y emociones de forma creativa en «__TITULO__»?",
      "act": "Exploración y experimentación: Prueban texturas, herramientas y combinaciones sensoriales vinculadas a «__TITULO__».\nDesarrollo de la propuesta creativa: Dan forma a su idea artística con autonomía y acompañamiento respetuoso.\nSocialización: Presentan su obra a sus compañeros explicando sus colores o sonidos.\nReflexión: Expresan qué disfrutaron del proceso creativo y aprecian el trabajo de los demás.",
      "rec": [
        "Mandiles infantiles y paleta gigante decorativa",
        "Témperas, esponjas, hisopos, pinceles y rodillos",
        "Cartulinas, papeles de texturas y goma",
        "Cordel y ganchitos para la galería de arte"
      ]
    },
    {
      "prop": "Que los niños y las niñas se expresen mediante la música, el canto, el ritmo y la danza creativa participando con entusiasmo en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Explora los elementos básicos del sonido, el ritmo y el movimiento corporal (__EDAD__) durante «__TITULO__», integrándose con alegría en las expresiones musicales del grupo.",
      "crit": [
        "Sigue el pulso y el ritmo con su cuerpo o instrumentos de percusión en «__TITULO__».",
        "Participa con alegría en las coreografías, rondas o canciones propuestas.",
        "Disfruta del trabajo colectivo respetando el espacio de sus compañeros."
      ],
      "evid": "Presentación musical/coreográfica grupal y dibujo rítmico de su experiencia en «__TITULO__».",
      "preg": "¿Qué pasaría si combinamos diferentes colores, texturas o ritmos en «__TITULO__»?",
      "act": "Exploración y experimentación: Descubren ritmos, trazos o elementos plásticos relacionados con «__TITULO__».\nDesarrollo de la propuesta creativa: Ejecutan su proyecto artístico combinando técnicas de su elección.\nSocialización: Organizan una pequeña galería del aula para compartir sus producciones.\nReflexión: Comentan qué descubrieron al experimentar y qué les gustaría volver a intentar.",
      "rec": [
        "Cajón, maracas, toc-toc, panderetas y cascabeles",
        "Cintas de colores, pañuelos y accesorios festivos",
        "Parlante con música tradicional e infantil",
        "Hojas bond y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas representen historias y personajes mediante el juego dramático y simbólico durante la sesión «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Representa sus ideas y vivencias a través del juego simbólico, títeres o dramatización (__EDAD__) en «__TITULO__», compartiendo espontáneamente su creación con el grupo.",
      "crit": [
        "Asume roles y utiliza gestos, voces o accesorios para dramatizar en «__TITULO__».",
        "Crea o decora elementos escénicos sencillos (máscaras, títeres o murales).",
        "Aplaude y valora con respeto la presentación de sus compañeros."
      ],
      "evid": "Juego dramático/teatral con accesorios elaborados por los niños en «__TITULO__».",
      "preg": "¿Cómo podemos contar algo especial a través de nuestra creación artística en «__TITULO__»?",
      "act": "Exploración y experimentación: Manipulan libremente recursos expresivos del arte para inspirarse en «__TITULO__».\nDesarrollo de la propuesta creativa: Construyen su creación personal expresando emociones e imaginación.\nSocialización: Comparten con entusiasmo su obra frente al grupo.\nReflexión: Valoramos juntos la diversidad y belleza de cada creación.",
      "rec": [
        "Baúl de disfraces, telas, sombreros y títeres",
        "Plantillas de máscaras o títeres de bajalenguas",
        "Lentejuelas, crayolas, goma y lanas",
        "Escenario o teatrino del aula"
      ]
    }
  ],
  "mat_cantidad": [
    {
      "prop": "Que los niños y las niñas resuelvan situaciones lúdicas relacionadas con «__TITULO__», manipulando material concreto, comparando colecciones y expresando con sus propias palabras las cantidades en el marco del proyecto «__PROYECTO__».",
      "des": "Utiliza el conteo espontáneo, comparaciones y seriaciones con material concreto del aula (__EDAD__) durante la experiencia «__TITULO__», comunicando qué hizo y cómo ordenó o agrupó los elementos.",
      "crit": [
        "Manipula y agrupa objetos concretos para resolver el reto propuesto en «__TITULO__».",
        "Expresa con sus propias palabras relaciones de cantidad o secuencia al explicar su trabajo.",
        "Participa con entusiasmo en los juegos matemáticos respetando el turno de sus compañeros."
      ],
      "evid": "Agrupaciones y seriaciones con material concreto y representación gráfica mediante dibujo sobre «__TITULO__».",
      "preg": "¿Cómo podemos agrupar, comparar y contar los elementos para resolver el reto de «__TITULO__»?",
      "act": "Familiarización con el problema: Comprenden mediante juego y material concreto en qué consiste el reto de «__TITULO__».\nBúsqueda y ejecución de estrategias: Exploran, agrupan, comparan o construyen usando material concreto y su cuerpo para resolverlo.\nSocialización de representaciones: Muestran y explican con sus propias palabras cómo resolvieron el reto usando objetos o dibujos.\nReflexión y formalización: Junto con la docente consolidan la noción matemática aprendida de forma sencilla.\nPlanteamiento de otros problemas: Aplican lo descubierto a una nueva situación cotidiana del aula.",
      "rec": [
        "Canasta sorpresa con materiales concretos",
        "Tapitas de colores, bloques lógicos y semillas",
        "Tarjetas numéricas y siluetas ilustradas",
        "Papelotes, hojas bond, crayolas y plumones",
        "Pandereta o equipo de sonido"
      ]
    },
    {
      "prop": "Que los niños y las niñas descubran nociones de cantidad, orden y agrupación mediante el juego «__TITULO__», usando cuantificadores ('muchos', 'pocos', 'más que', 'menos que') y conteo espontáneo en el marco del proyecto «__PROYECTO__».",
      "des": "Establece relaciones entre objetos de su entorno según sus características perceptuales (__EDAD__) al agrupar, comparar y contar colecciones durante «__TITULO__», representándolas con material concreto y dibujos.",
      "crit": [
        "Agrupa y compara colecciones de objetos según criterios propios o sugeridos en «__TITULO__».",
        "Utiliza cuantificadores y el conteo espontáneo para describir sus agrupaciones.",
        "Representa mediante el dibujo o modelado la solución del reto matemático."
      ],
      "evid": "Colecciones clasificadas en bandejas, conteo verbal y ficha creativa de registro sobre «__TITULO__».",
      "preg": "¿Dónde habrá más, menos o la misma cantidad en «__TITULO__»? ¿Cómo lo podemos comprobar?",
      "act": "Familiarización con el problema: Escuchan y observan la situación problemática lúdica sobre «__TITULO__», identificando qué se busca resolver.\nBúsqueda y ejecución de estrategias: Prueban diversas ideas manipulando bloques, tapitas o figuras en equipo.\nSocialización de representaciones: Comparten sus estrategias y representaciones gráficas frente a sus compañeros.\nReflexión y formalización: Revisan juntos qué funcionó y verbalizan los conceptos matemáticos trabajados.\nPlanteamiento de otros problemas: Resuelven un reto corto adicional con otros objetos del salón.",
      "rec": [
        "Títere 'Numerín' y mochila viajera",
        "Aros de colores y silbato",
        "Bandejas clasificadoras, ganchos de ropa y botones grandes",
        "Plastilina, hojas bond y plumones gruesos"
      ]
    },
    {
      "prop": "Que los niños y las niñas experimenten el conteo, la correspondencia y el ordenamiento de objetos participando activamente en la tiendita/feria lúdica de «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Realiza seriaciones, correspondencias y conteos de hasta 10 elementos en situaciones cotidianas de juego (__EDAD__) vinculadas a «__TITULO__», explicando los pasos que siguió.",
      "crit": [
        "Realiza conteos y correspondencias uno a uno con seguridad durante «__TITULO__».",
        "Ordena elementos siguiendo un criterio (tamaño, cantidad o secuencia).",
        "Comparte los materiales matemáticos de su mesa con alegría y respeto."
      ],
      "evid": "Juego de roles matemático con conteo de elementos reales y cartel gráfico grupal de «__TITULO__».",
      "preg": "¿De qué maneras diferentes podemos ordenar o repartir los materiales en «__TITULO__»?",
      "act": "Familiarización con el problema: Dialogan sobre el desafío matemático de «__TITULO__» asegurando que todos comprendan la consigna.\nBúsqueda y ejecución de estrategias: Vivencian el reto con el cuerpo y luego con material concreto estructurado y no estructurado.\nSocialización de representaciones: Explican oralmente sus procedimientos y muestran sus registros en papel.\nReflexión y formalización: Formalizan la idea matemática principal a partir de sus propios hallazgos.\nPlanteamiento de otros problemas: Proponen o resuelven una variante divertida usando lo aprendido.",
      "rec": [
        "Alfombra o camino numérico de piso",
        "Mantel mágico y claves rítmicas",
        "Pompones de colores, pinzas y vasitos numerados",
        "Siluetas autoadhesivas, goma y hojas de trabajo"
      ]
    },
    {
      "prop": "Que los niños y las niñas desarrollen su pensamiento matemático ordenando, seriando y contando elementos a través de la aventura lúdica «__TITULO__», comunicando sus descubrimientos en el marco del proyecto «__PROYECTO__».",
      "des": "Usa estrategias de conteo y comparación de cantidades o pesos (__EDAD__) al explorar materiales concretos en «__TITULO__», expresando nociones como 'antes', 'después', 'muchos' o 'pocos'.",
      "crit": [
        "Resuelve el desafío de «__TITULO__» empleando estrategias propias de conteo y orden.",
        "Verbaliza el criterio que utilizó para agrupar o seriar sus materiales.",
        "Escucha y valora las estrategias utilizadas por sus compañeros."
      ],
      "evid": "Construcción de series/colecciones con material reciclado y exposición breve de su dibujo sobre «__TITULO__».",
      "preg": "¿Cómo sabremos cuántos elementos necesitamos en «__TITULO__» sin equivocarnos?",
      "act": "Familiarización con el problema: Observan los materiales y comentan con la docente el problema planteado en «__TITULO__».\nBúsqueda y ejecución de estrategias: Aplican estrategias propias de conteo, clasificación o ubicación espacial.\nSocialización de representaciones: Exponen sus trabajos concretos y gráficos comparando distintas soluciones.\nReflexión y formalización: Consolidan el aprendizaje nombrando con claridad las relaciones descubiertas.\nPlanteamiento de otros problemas: Llevan la noción aprendida a un juego rápido en los sectores del aula.",
      "rec": [
        "Figuras imantadas y pizarra acrílica",
        "Cubos encajables, chapitas y conos decorados",
        "Témperas para sellos, papelotes y crayolas",
        "Carteles con números y cuantificadores"
      ]
    }
  ],
  "mat_forma": [
    {
      "prop": "Que los niños y las niñas exploren formas, tamaños y ubicaciones espaciales a través de «__TITULO__», relacionándolas con los objetos de su entorno cotidiano en el marco del proyecto «__PROYECTO__».",
      "des": "Relaciona objetos del aula con formas geométricas y nociones espaciales (__EDAD__) al participar en «__TITULO__», representándolas con su cuerpo, material concreto y dibujos.",
      "crit": [
        "Identifica y relaciona formas o tamaños usando material concreto en «__TITULO__».",
        "Comunica dónde ubicó los objetos y qué características observó.",
        "Colabora con sus compañeros cuidando los materiales del aula."
      ],
      "evid": "Construcciones con figuras/objetos concretos y ficha gráfica sobre «__TITULO__».",
      "preg": "¿Qué formas, tamaños o recorridos esconden los objetos de «__TITULO__» y cómo podemos descubrirlos?",
      "act": "Familiarización con el problema: Comprenden mediante juego y material concreto en qué consiste el reto de «__TITULO__».\nBúsqueda y ejecución de estrategias: Exploran, agrupan, comparan o construyen usando material concreto y su cuerpo para resolverlo.\nSocialización de representaciones: Muestran y explican con sus propias palabras cómo resolvieron el reto usando objetos o dibujos.\nReflexión y formalización: Junto con la docente consolidan la noción matemática aprendida de forma sencilla.\nPlanteamiento de otros problemas: Aplican lo descubierto a una nueva situación cotidiana del aula.",
      "rec": [
        "Bolsa mágica con siluetas grandes",
        "Bloques y figuras geométricas de madera o microporoso",
        "Cinta masking tape de colores",
        "Hojas bond, goma y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas se orienten en el espacio y reconozcan desplazamientos y longitudes ('cerca', 'lejos', 'adelante', 'atrás', 'largo', 'corto') jugando en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Expresa la ubicación de personas y objetos en el espacio y realiza desplazamientos (__EDAD__) durante «__TITULO__», utilizando material concreto y representaciones gráficas.",
      "crit": [
        "Realiza desplazamientos y ubica objetos usando nociones espaciales en «__TITULO__».",
        "Compara longitudes o formas entre dos o más elementos del aula.",
        "Explica el recorrido o construcción que realizó con su equipo."
      ],
      "evid": "Maqueta o recorrido espacial construido en equipo y dibujo del trayecto en «__TITULO__».",
      "preg": "¿Cómo podemos ubicarnos o construir usando las formas de «__TITULO__»?",
      "act": "Familiarización con el problema: Escuchan y observan la situación problemática lúdica sobre «__TITULO__», identificando qué se busca resolver.\nBúsqueda y ejecución de estrategias: Prueban diversas ideas manipulando bloques, tapitas o figuras en equipo.\nSocialización de representaciones: Comparten sus estrategias y representaciones gráficas frente a sus compañeros.\nReflexión y formalización: Revisan juntos qué funcionó y verbalizan los conceptos matemáticos trabajados.\nPlanteamiento de otros problemas: Resuelven un reto corto adicional con otros objetos del salón.",
      "rec": [
        "Mapa del tesoro ilustrado y flechas de piso",
        "Túnel psicomotriz, cajas y bloques de construcción",
        "Lanas de diferentes longitudes y cintas de colores",
        "Cartulinas, crayolas y stickers"
      ]
    },
    {
      "prop": "Que los niños y las niñas creen construcciones creativas combinando formas bidimensionales y tridimensionales durante la experiencia «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Modela y construye objetos de su entorno empleando figuras y cuerpos geométricos (__EDAD__) en «__TITULO__», describiendo sus formas y tamaños con vocabulario cotidiano.",
      "crit": [
        "Combina diversas formas y bloques para crear figuras vinculadas a «__TITULO__».",
        "Describe las características (lados, curvas, tamaños) de los materiales que usó.",
        "Participa activamente en el orden y cuidado de las piezas geométricas."
      ],
      "evid": "Collage y construcción tridimensional con formas geométricas sobre «__TITULO__».",
      "preg": "¿En qué se parecen y diferencian las formas que encontraremos hoy en «__TITULO__»?",
      "act": "Familiarización con el problema: Dialogan sobre el desafío matemático de «__TITULO__» asegurando que todos comprendan la consigna.\nBúsqueda y ejecución de estrategias: Vivencian el reto con el cuerpo y luego con material concreto estructurado y no estructurado.\nSocialización de representaciones: Explican oralmente sus procedimientos y muestran sus registros en papel.\nReflexión y formalización: Formalizan la idea matemática principal a partir de sus propios hallazgos.\nPlanteamiento de otros problemas: Proponen o resuelven una variante divertida usando lo aprendido.",
      "rec": [
        "Caja de siluetas y linterna",
        "Cintas elásticas y tangram infantil gigante",
        "Palitos bajalenguas, plastilina y bloques",
        "Figuras de papel lustre, goma y hojas bond"
      ]
    },
    {
      "prop": "Que los niños y las niñas comparen tamaños, longitudes y posiciones de los objetos del entorno mediante retos cooperativos en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Emplea estrategias de ensayo y error al encajar, medir y ubicar elementos (__EDAD__) durante «__TITULO__», verbalizando sus hallazgos frente al grupo.",
      "crit": [
        "Explora y compara tamaños o ubicaciones espaciales en «__TITULO__».",
        "Usa expresiones espaciales ('arriba', 'abajo', 'dentro', 'fuera', 'al lado') con pertinencia.",
        "Muestra iniciativa y creatividad al representar gráficamente lo aprendido."
      ],
      "evid": "Juego de encaje/ubicación espacial y lámina decorada por los niños sobre «__TITULO__».",
      "preg": "¿Cómo resolveremos el reto espacial y de formas en «__TITULO__»?",
      "act": "Familiarización con el problema: Observan los materiales y comentan con la docente el problema planteado en «__TITULO__».\nBúsqueda y ejecución de estrategias: Aplican estrategias propias de conteo, clasificación o ubicación espacial.\nSocialización de representaciones: Exponen sus trabajos concretos y gráficos comparando distintas soluciones.\nReflexión y formalización: Consolidan el aprendizaje nombrando con claridad las relaciones descubiertas.\nPlanteamiento de otros problemas: Llevan la noción aprendida a un juego rápido en los sectores del aula.",
      "rec": [
        "Dado gigante ilustrado",
        "Aros, telas y claves musicales",
        "Geoplanos infantiles y ligas de colores",
        "Hojas bond, lápices y colores"
      ]
    }
  ],
  "ps_convive": [
    {
      "prop": "Que los niños y las niñas fortalezcan la convivencia respetuosa, la empatía, la valoración personal y la inclusión participando activamente en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Interactúa de manera respetuosa y solidaria con sus compañeros y adultos (__EDAD__) durante «__TITULO__», reconociendo que todos somos valiosos y practicando acuerdos de buen trato.",
      "crit": [
        "Participa con respeto, empatía y buen trato hacia todos sus compañeros en «__TITULO__».",
        "Expresa sus emociones, gustos o ideas valorando las diferencias de los demás.",
        "Cumple los acuerdos de convivencia establecidos en el aula."
      ],
      "evid": "Participación en dinámicas integradoras, compromisos de buen trato y dibujo alusivo a «__TITULO__».",
      "preg": "¿Qué problema o situación debemos resolver juntos en «__TITULO__» para convivir en armonía?",
      "act": "Problematización: Se presenta una situación cotidiana o lámina sobre «__TITULO__» que plantea un reto de convivencia.\nAnálisis de situaciones: Los niños observan y comentan qué está ocurriendo y cómo se sienten los involucrados.\nDiálogo y reflexión: En asamblea escuchan distintas opiniones, reconociendo la importancia del respeto y los acuerdos.\nToma de decisiones: Acuerdan normas o soluciones concretas para convivir mejor en «__TITULO__».\nParticipación: Ponen en práctica los acuerdos en una actividad grupal colaborativa y dibujan su compromiso.",
      "rec": [
        "Títeres, video corto o láminas sobre convivencia e inclusión",
        "Espejo o tarjetas de emociones",
        "Papelotes, témperas para huellas y crayolas",
        "Música alegre de integración"
      ]
    },
    {
      "prop": "Que los niños y las niñas reconozcan sus cualidades únicas, expresen sus emociones con seguridad y celebren la alegría de compartir en comunidad a través de «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Se reconoce como miembro importante de su aula y familia (__EDAD__), expresando sus emociones, gustos y practicando hábitos de cuidado y buen trato durante «__TITULO__».",
      "crit": [
        "Reconoce y expresa sus cualidades, gustos o emociones durante «__TITULO__».",
        "Muestra actitudes de cariño, inclusión y ayuda mutua con sus amigos.",
        "Propone o practica acciones sencillas para el bienestar del aula."
      ],
      "evid": "Rueda de cualidades/emociones y creación del 'Árbol o Mural de la Amistad' sobre «__TITULO__».",
      "preg": "¿Qué acuerdos y decisiones nos ayudarán a compartir con respeto en «__TITULO__»?",
      "act": "Problematización: Mediante un títere se dramatiza un conflicto sencillo relacionado con «__TITULO__».\nAnálisis de situaciones: Identifican por qué ocurrió el problema y qué acciones ayudan o lastiman.\nDiálogo y reflexión: Conversan en círculo expresando ideas con respeto y esperando su turno.\nToma de decisiones: Eligen democráticamente los acuerdos que pondrán en práctica en el aula.\nParticipación: Ejecutan un juego cooperativo aplicando las decisiones tomadas en «__TITULO__».",
      "rec": [
        "Caja sorpresa con espejo interior",
        "Siluetas de corazones o manos de cartulina",
        "Fotografías o dibujos de los niños, goma y colores",
        "Canción sobre la amistad y el buen trato"
      ]
    },
    {
      "prop": "Que los niños y las niñas propongan acuerdos de convivencia, practiquen el cuidado de los espacios comunes y participen con alegría y autonomía en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Participa en la construcción colectiva de acuerdos y normas basadas en el respeto y el bienestar de todos (__EDAD__) al desarrollar la experiencia «__TITULO__».",
      "crit": [
        "Propone ideas y acuerdos para convivir en armonía durante «__TITULO__».",
        "Colabora en el cuidado de los materiales y espacios compartidos del jardín.",
        "Expresa cómo se siente al trabajar unido con sus compañeros."
      ],
      "evid": "Asamblea democrática infantil y cartel ilustrado de acuerdos sobre «__TITULO__».",
      "preg": "¿Cómo podemos cuidar a nuestros compañeros y a nuestro entorno durante «__TITULO__»?",
      "act": "Problematización: Observan un caso ilustrado sobre el cuidado del aula y los amigos vinculado a «__TITULO__».\nAnálisis de situaciones: Comparan conductas positivas y negativas expresando sus razones con sencillez.\nDiálogo y reflexión: Reflexionan sobre cómo sentirse bien todos cuando compartimos y nos cuidamos.\nToma de decisiones: Definen compromisos grupales que la docente registra en un papelote.\nParticipación: Asumen pequeños roles de colaboración y estampan su firma o huella en los acuerdos.",
      "rec": [
        "Láminas grandes de situaciones de convivencia",
        "Medallas o distintivos de 'Brigada del Buen Trato'",
        "Papelotes, témperas lavables y toallitas húmedas",
        "Hojas bond y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas valoren sus costumbres, tradiciones, hábitos saludables y el sentido de pertenencia a su familia y escuela participando en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Se interesa por conocer y compartir costumbres, celebraciones y prácticas de bienestar (__EDAD__) junto a sus compañeros durante la sesión «__TITULO__».",
      "crit": [
        "Comparte con entusiasmo sus vivencias familiares o escolares sobre «__TITULO__».",
        "Respeta y valora las ideas, costumbres y aportes de sus compañeros.",
        "Demuestra autonomía y alegría en las actividades colectivas."
      ],
      "evid": "Compartir vivencial en aula y collage grupal conmemorativo de «__TITULO__».",
      "preg": "¿Qué pasaría si no escuchamos ni respetamos los turnos en «__TITULO__»?",
      "act": "Problematización: Se plantea un dilema breve con juguetes o materiales del salón relacionado con «__TITULO__».\nAnálisis de situaciones: Analizan juntos las consecuencias de no respetar turnos o normas.\nDiálogo y reflexión: Dialogan proponiendo formas amables de resolver la situación.\nToma de decisiones: Seleccionan la mejor solución acordada por todos.\nParticipación: Comparten materiales en equipo demostrando lo acordado durante «__TITULO__».",
      "rec": [
        "Álbum ilustrado o mural de fotografías",
        "Banderines, cartulinas de colores y papeles decorativos",
        "Equipo de sonido con música alegre",
        "Crayolas, plumones y goma"
      ]
    }
  ],
  "ps_identidad": [
    {
      "prop": "Que los niños y las niñas fortalezcan la convivencia respetuosa, la empatía, la valoración personal y la inclusión participando activamente en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Interactúa de manera respetuosa y solidaria con sus compañeros y adultos (__EDAD__) durante «__TITULO__», reconociendo que todos somos valiosos y practicando acuerdos de buen trato.",
      "crit": [
        "Participa con respeto, empatía y buen trato hacia todos sus compañeros en «__TITULO__».",
        "Expresa sus emociones, gustos o ideas valorando las diferencias de los demás.",
        "Cumple los acuerdos de convivencia establecidos en el aula."
      ],
      "evid": "Participación en dinámicas integradoras, compromisos de buen trato y dibujo alusivo a «__TITULO__».",
      "preg": "¿Cómo nos sentimos frente a lo que vivimos en «__TITULO__» y qué nos hace únicos?",
      "act": "Vivencia de experiencias: Los niños participan en un juego simbólico o dinámica corporal cercana a «__TITULO__».\nReconocimiento de sí mismos: Identifican sus gustos, características personales y posibilidades al desarrollar «__TITULO__».\nExpresión de emociones: Comparten con palabras, gestos o tarjetas de caritas cómo se sienten durante la experiencia.\nValoración personal: La docente refuerza con afecto sus logros y cualidades únicas, promoviendo la autoconfianza.\nReflexión: En ronda conversan sobre lo vivido en «__TITULO__» y cómo cuidarse y quererse a sí mismos.",
      "rec": [
        "Títeres, video corto o láminas sobre convivencia e inclusión",
        "Espejo o tarjetas de emociones",
        "Papelotes, témperas para huellas y crayolas",
        "Música alegre de integración"
      ]
    },
    {
      "prop": "Que los niños y las niñas reconozcan sus cualidades únicas, expresen sus emociones con seguridad y celebren la alegría de compartir en comunidad a través de «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Se reconoce como miembro importante de su aula y familia (__EDAD__), expresando sus emociones, gustos y practicando hábitos de cuidado y buen trato durante «__TITULO__».",
      "crit": [
        "Reconoce y expresa sus cualidades, gustos o emociones durante «__TITULO__».",
        "Muestra actitudes de cariño, inclusión y ayuda mutua con sus amigos.",
        "Propone o practica acciones sencillas para el bienestar del aula."
      ],
      "evid": "Rueda de cualidades/emociones y creación del 'Árbol o Mural de la Amistad' sobre «__TITULO__».",
      "preg": "¿Qué podemos hacer para cuidarnos y expresar nuestras emociones con respeto en «__TITULO__»?",
      "act": "Vivencia de experiencias: Exploramos situaciones cotidianas con títeres y espejos vinculadas a «__TITULO__».\nReconocimiento de sí mismos: Se observan y nombran lo que más les gusta de sí mismos y de sus compañeros.\nExpresión de emociones: Representan con gestos y voz distintas emociones que surgen en «{t}».\nValoración personal: Reciben palabras positivas del grupo valorando su esfuerzo y autonomía.\nReflexión: Dialogan sobre qué aprendieron de sí mismos al participar en «__TITULO__».",
      "rec": [
        "Caja sorpresa con espejo interior",
        "Siluetas de corazones o manos de cartulina",
        "Fotografías o dibujos de los niños, goma y colores",
        "Canción sobre la amistad y el buen trato"
      ]
    },
    {
      "prop": "Que los niños y las niñas propongan acuerdos de convivencia, practiquen el cuidado de los espacios comunes y participen con alegría y autonomía en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Participa en la construcción colectiva de acuerdos y normas basadas en el respeto y el bienestar de todos (__EDAD__) al desarrollar la experiencia «__TITULO__».",
      "crit": [
        "Propone ideas y acuerdos para convivir en armonía durante «__TITULO__».",
        "Colabora en el cuidado de los materiales y espacios compartidos del jardín.",
        "Expresa cómo se siente al trabajar unido con sus compañeros."
      ],
      "evid": "Asamblea democrática infantil y cartel ilustrado de acuerdos sobre «__TITULO__».",
      "preg": "¿Qué cualidades descubrimos en nosotros mismos al participar en «__TITULO__»?",
      "act": "Vivencia de experiencias: Vivencian dinámicas sensoriales y de movimiento inspiradas en «__TITULO__».\nReconocimiento de sí mismos: Reconocen lo que pueden hacer por sí solos y aquello en lo que desean mejorar.\nExpresión de emociones: Expresan sus sentimientos mediante el dibujo y el diálogo respetuoso.\nValoración personal: Celebran en grupo la identidad y los talentos de cada niño y niña.\nReflexión: Comentan qué les gustó más de conocerse mejor durante «__TITULO__».",
      "rec": [
        "Láminas grandes de situaciones de convivencia",
        "Medallas o distintivos de 'Brigada del Buen Trato'",
        "Papelotes, témperas lavables y toallitas húmedas",
        "Hojas bond y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas valoren sus costumbres, tradiciones, hábitos saludables y el sentido de pertenencia a su familia y escuela participando en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Se interesa por conocer y compartir costumbres, celebraciones y prácticas de bienestar (__EDAD__) junto a sus compañeros durante la sesión «__TITULO__».",
      "crit": [
        "Comparte con entusiasmo sus vivencias familiares o escolares sobre «__TITULO__».",
        "Respeta y valora las ideas, costumbres y aportes de sus compañeros.",
        "Demuestra autonomía y alegría en las actividades colectivas."
      ],
      "evid": "Compartir vivencial en aula y collage grupal conmemorativo de «__TITULO__».",
      "preg": "¿Cómo demostramos autonomía y valoración personal durante «__TITULO__»?",
      "act": "Vivencia de experiencias: Dramatizan escenas breves de la vida diaria relacionadas con «__TITULO__».\nReconocimiento de sí mismos: Mencionan sus preferencias, hábitos y cualidades frente al grupo.\nExpresión de emociones: Señalan con apoyos visuales qué emoción sienten y cómo regularla.\nValoración personal: Arman un mural donde cada niño destaca una cualidad especial suya.\nReflexión: Reflexionan brevemente sobre la importancia de respetarse y valorarse en «__TITULO__».",
      "rec": [
        "Álbum ilustrado o mural de fotografías",
        "Banderines, cartulinas de colores y papeles decorativos",
        "Equipo de sonido con música alegre",
        "Crayolas, plumones y goma"
      ]
    }
  ],
  "ps_religion": [
    {
      "prop": "Que los niños y las niñas reconozcan el amor de Dios, la bondad y el respeto al prójimo a través de la experiencia «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Expresa por propia iniciativa el amor y cuidado que recibe de su entorno (__EDAD__) y participa en gestos de solidaridad y gratitud durante «__TITULO__».",
      "crit": [
        "Escucha con atención el relato bíblico y comprende su mensaje principal en «__TITULO__».",
        "Expresa con dibujos, canto u oración lo que siente y aprendió.",
        "Propone y practica acciones de amor, ayuda y respeto con sus compañeros."
      ],
      "evid": "Dibujo o trabajo manual sobre la enseñanza de «__TITULO__» y compromiso oral de buen trato.",
      "preg": "¿Qué enseñanza de amor y bondad nos invita a practicar hoy «__TITULO__»?",
      "act": "Observación de situaciones: Observan láminas o escenas cotidianas relacionadas con «__TITULO__» y comentan lo que ven.\nEscucha y comprensión de relatos bíblicos: Escuchan un relato bíblico adaptado a la edad vinculado a «__TITULO__» y responden preguntas sencillas.\nReflexión: Dialogan sobre el mensaje de amor, respeto y cuidado de la creación que deja el relato.\nExpresión: Expresan lo comprendido mediante un dibujo, canto, oración breve o dramatización.\nVivencia de valores: Asumen un gesto concreto de cariño, ayuda o gratitud para practicarlo en el aula y en casa.",
      "rec": [
        "Biblia infantil o láminas ilustradas",
        "Caja decorada y corazón dorado",
        "Hojas bond, crayolas y papel de colores",
        "Cancionero o audio suave"
      ]
    },
    {
      "prop": "Que los niños y las niñas descubran valores de gratitud, solidaridad y cuidado de la creación participando en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Demuestra su amor al prójimo acogiendo y compartiendo con todos (__EDAD__) durante la experiencia «__TITULO__».",
      "crit": [
        "Participa con respeto en la escucha y diálogo sobre «__TITULO__».",
        "Reconoce valores como compartir, ayudar y agradecer.",
        "Representa gráficamente la enseñanza vivida hoy."
      ],
      "evid": "Ficha gráfica creativa y expresión oral de gratitud sobre «__TITULO__».",
      "preg": "¿Cómo podemos cuidar la creación y amar a nuestro prójimo a partir de «__TITULO__»?",
      "act": "Observación de situaciones: Exploran objetos o imágenes de la vida diaria que nos acercan al tema «__TITULO__».\nEscucha y comprensión de relatos bíblicos: Con apoyo de imágenes grandes escuchan atentamente la narración bíblica de «__TITULO__».\nReflexión: Conversan en asamblea sobre cómo nos enseña a ser buenos amigos y agradecer.\nExpresión: Plasman en una hoja o mural el momento del relato que más les conmovió.\nVivencia de valores: Proponen una acción amable para compartir con su familia o compañeros hoy.",
      "rec": [
        "Fotografías o tarjetas de valores",
        "Láminas del relato bíblico",
        "Plastilina, crayolas y stickers",
        "Equipo de sonido"
      ]
    },
    {
      "prop": "Que los niños y las niñas reflexionen sobre el cariño, el perdón y la convivencia armoniosa a partir del relato de «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Participa en momentos de oración, canto y diálogo sobre valores cristianos (__EDAD__) vinculados a «__TITULO__».",
      "crit": [
        "Identifica actitudes positivas en el relato trabajado en «__TITULO__».",
        "Se expresa con cariño y respeto hacia sus compañeros.",
        "Asume un compromiso sencillo para practicar en casa."
      ],
      "evid": "Tarjeta de compromiso de valores decorada y participación en la oración sobre «__TITULO__».",
      "preg": "¿Qué nos dice el relato sobre ser buenas personas y compartir con alegría en «__TITULO__»?",
      "act": "Observación de situaciones: Analizan una breve escena con títeres sobre ayudar y compartir en «__TITULO__».\nEscucha y comprensión de relatos bíblicos: Escuchan y comentan un relato breve sobre el amor de Dios relacionado con «__TITULO__».\nReflexión: Reconocen la importancia de agradecer, perdonar y cuidar a los demás.\nExpresión: Cantan una canción alegre y decoran una tarjeta o dibujo simbólico.\nVivencia de valores: Se comprometen a practicar el valor trabajado durante el juego y las rutinas.",
      "rec": [
        "Títere y láminas ilustradas",
        "Cartulinas pequeñas para tarjetas",
        "Plumones, colores y goma",
        "Mural de los valores"
      ]
    },
    {
      "prop": "Que los niños y las niñas vivencien valores de amor y cuidado hacia las personas y la naturaleza durante «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Reconoce y agradece con espontaneidad lo bueno de su familia, amigos y entorno (__EDAD__) al participar en «__TITULO__».",
      "crit": [
        "Escucha con respeto el relato bíblico adaptado sobre «__TITULO__».",
        "Comunica con sus palabras cómo practicará el valor aprendido.",
        "Crea una expresión gráfica alusiva al mensaje."
      ],
      "evid": "Creación gráfica simbólica y registro grupal de acciones de amor en «__TITULO__».",
      "preg": "¿De qué manera podemos vivir los valores aprendidos hoy en «__TITULO__» con nuestra familia y amigos?",
      "act": "Observación de situaciones: Identifican gestos de bondad y cuidado en fotografías presentadas para «__TITULO__».\nEscucha y comprensión de relatos bíblicos: Participan en la lectura ilustrada del relato bíblico asociado a «__TITULO__».\nReflexión: Dialogan con sencillez sobre qué nos invita a mejorar esta enseñanza.\nExpresión: Realizan una oración de agradecimiento y representan el mensaje con plastilina o crayolas.\nVivencia de valores: Llevan un pequeño compromiso de amor y respeto para vivir en casa.",
      "rec": [
        "Elementos naturales y láminas a color",
        "Papelote y plumones gruesos",
        "Hojas de aplicación y crayolas",
        "Audio musical instrumental"
      ]
    }
  ],
  "psico_motricidad": [
    {
      "prop": "Que los niños y las niñas se desenvuelvan con autonomía explorando las posibilidades de movimiento de su cuerpo, coordinación y equilibrio durante «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Realiza acciones y juegos motrices de manera autónoma (__EDAD__) regulando su velocidad, fuerza y equilibrio al participar en «__TITULO__» y expresando corporalmente sus emociones.",
      "crit": [
        "Coordina sus movimientos corporales con seguridad y autonomía en «__TITULO__».",
        "Respeta el espacio propio y el de sus compañeros durante el juego motriz.",
        "Representa gráficamente la experiencia corporal vivida."
      ],
      "evid": "Desenvolvimiento corporal en el circuito/juego motriz y dibujo de su experiencia en «__TITULO__».",
      "preg": "¿De qué maneras seguras y creativas podemos mover nuestro cuerpo en «__TITULO__»?",
      "act": "Asamblea: En ronda acordamos las normas de cuidado y uso de los materiales para «__TITULO__».\nExpresividad motriz: Los niños exploran libremente el espacio y los materiales con movimientos espontáneos.\nDesarrollo de la actividad motriz: Realizan el circuito o juego motor de «__TITULO__» con desplazamientos, equilibrio, saltos y coordinación.\nRelajación: Vuelven a la calma respirando suave y escuchando música tranquila sobre colchonetas.\nExpresión gráfico-plástica: Representan con dibujo o plastilina lo que más disfrutaron mover y jugar.\nCierre: Comparten brevemente su experiencia y su producción con el grupo.",
      "rec": [
        "Aros, conos, cintas y pelotas suaves",
        "Equipo de sonido con música rítmica y melodía de relajación",
        "Petates o colchonetas",
        "Hojas bond y crayolas"
      ]
    },
    {
      "prop": "Que los niños y las niñas afiancen su coordinación motora gruesa y fina, orientación espacial y control postural a través del circuito de aventuras «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Coordina movimientos para desplazarse con seguridad y utiliza objetos con precisión (__EDAD__) orientándose en el espacio y el tiempo durante «__TITULO__».",
      "crit": [
        "Supera con autonomía los desafíos de equilibrio y coordinación en «__TITULO__».",
        "Regula su fuerza y velocidad cuidando su cuerpo y el de sus amigos.",
        "Verbaliza y dibuja las acciones motrices que realizó."
      ],
      "evid": "Participación en el circuito motor y modelado/dibujo de su cuerpo en movimiento durante «__TITULO__».",
      "preg": "¿Cómo mantendremos el equilibrio, la coordinación y el cuidado de los amigos en «__TITULO__»?",
      "act": "Asamblea: Dialogamos en el patio sobre el juego de «__TITULO__» y cómo cuidaremos nuestro cuerpo y al compañero.\nExpresividad motriz: Experimentan distintas formas de moverse libremente al ritmo de la pandereta.\nDesarrollo de la actividad motriz: Participan en estaciones motrices de coordinación y equilibrio propias de «__TITULO__».\nRelajación: Realizan estiramientos suaves y ejercicios de respiración profunda.\nExpresión gráfico-plástica: Dibujan en su hoja el recorrido o movimiento corporal que más les gustó.\nCierre: Conversan en círculo sobre cómo se sintió su cuerpo antes y después de jugar.",
      "rec": [
        "Colchonetas, vigas o cintas de equilibrio y aros",
        "Pelotas de trapo y cestas de colores",
        "Pandereta y música instrumental de relajación",
        "Plastilina, hojas bond y plumones"
      ]
    },
    {
      "prop": "Que los niños y las niñas expresen corporalmente sus sensaciones, ritmos y emociones mediante juegos motores cooperativos en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Expresa corporalmente sus sensaciones y emociones a través del tono, gesto, postura, ritmo y movimiento (__EDAD__) en situaciones lúdicas de «__TITULO__».",
      "crit": [
        "Se desplaza con soltura adaptando sus movimientos al ritmo y las consignas de «__TITULO__».",
        "Disfruta del juego motor cooperativo respetando los acuerdos de seguridad.",
        "Plasma mediante el dibujo la vivencia corporal realizada."
      ],
      "evid": "Juegos cooperativos con paracaídas/telas y representación gráfica de «__TITULO__».",
      "preg": "¿Qué partes de nuestro cuerpo usaremos para superar los retos motrices de «__TITULO__»?",
      "act": "Asamblea: Recordamos acuerdos de seguridad y exploramos visualmente los recursos para «__TITULO__».\nExpresividad motriz: Se desplazan libremente con aros, cintas o telas según su iniciativa.\nDesarrollo de la actividad motriz: Superan retos corporales de saltos, giros y lanzamientos en «__TITULO__».\nRelajación: Descansan con los ojos cerrados escuchando sonidos suaves de la naturaleza.\nExpresión gráfico-plástica: Modelan o pintan su momento favorito de la sesión motriz.\nCierre: Exponen sus dibujos y verbalizan sus logros motores.",
      "rec": [
        "Tela grande multicolor o paracaídas lúdico",
        "Pelotas plásticas livianas y globos",
        "Parlante con música dinámica y sonidos de la naturaleza",
        "Hojas bond, crayolas y témperas"
      ]
    },
    {
      "prop": "Que los niños y las niñas descubran su predominio lateral, equilibrio postural y precisión óculo-manual y óculo-podal jugando en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Explora y descubre su lado dominante y sus posibilidades de movimiento por propia iniciativa (__EDAD__) al realizar desafíos motrices en «__TITULO__».",
      "crit": [
        "Realiza lanzamientos, saltos o desplazamientos con coordinación en «__TITULO__».",
        "Demuestra autonomía, confianza y alegría al explorar nuevos movimientos.",
        "Comenta qué parte de su cuerpo utilizó más durante la actividad."
      ],
      "evid": "Participación en estación de puntería/equilibrio y dibujo libre sobre «__TITULO__».",
      "preg": "¿Cómo nos sentiremos al movernos libremente y luego volver a la calma en «__TITULO__»?",
      "act": "Asamblea: Nos reunimos para presentar los materiales y reglas de cuidado en «__TITULO__».\nExpresividad motriz: Juegan corporalmente de manera libre expresando energía y creatividad.\nDesarrollo de la actividad motriz: Ejecutan dinámicas motrices cooperativas enfocadas en «__TITULO__».\nRelajación: Regulan su respiración imaginando inflar y desinflar un globo.\nExpresión gráfico-plástica: Plasman gráficamente lo vivido durante el circuito en el aula.\nCierre: Valoran su participación y la de sus compañeros con un aplauso.",
      "rec": [
        "Túnel de gateo, conos, sogas y bolos infantiles",
        "Bolsitas de semillas o pelotas pequeñas",
        "Música para cuento motor y relajación",
        "Hojas de dibujo y colores"
      ]
    }
  ],
  "cyt_indaga": [
    {
      "prop": "Que los niños y las niñas exploren con curiosidad, formulen preguntas e hipótesis y descubran hechos de su entorno natural o físico mediante la indagación «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Hace preguntas que expresan su curiosidad sobre objetos, seres vivos o fenómenos (__EDAD__) y obtiene información al observar, manipular y experimentar durante «__TITULO__».",
      "crit": [
        "Formula preguntas e hipótesis sencillas antes de experimentar en «__TITULO__».",
        "Observa y manipula materiales registrando los cambios o características que descubre.",
        "Comunica de forma oral y gráfica los resultados de su indagación."
      ],
      "evid": "Experimento/exploración vivencial y ficha de registro científico infantil sobre «__TITULO__».",
      "preg": "¿Qué creen que ocurrirá en «__TITULO__» y cómo podemos comprobarlo como pequeños investigadores?",
      "act": "Problematización: Plantean una pregunta curiosa e investigable a partir de la observación de «__TITULO__».\nPlanteamiento de hipótesis: Expresan sus predicciones e ideas iniciales sobre qué ocurrirá y la docente las anota.\nElaboración del plan de acción: Acuerdan qué materiales e instrumentos sencillos usarán para investigar.\nRecojo y registro de datos: Exploran, experimentan con lupas o recipientes y registran con dibujos lo observado.\nAnálisis de resultados: Comparan lo que descubrieron con sus hipótesis iniciales.\nEstructuración del saber construido: Construyen juntos una conclusión sencilla sobre lo indagado.\nEvaluación y comunicación: Comparten sus hallazgos y dibujos de «__TITULO__» explicando qué aprendieron.",
      "rec": [
        "Lupas infantiles, bandejas y envases transparentes",
        "Elementos naturales o materiales de experimentación seguros",
        "Papelote de hipótesis y conclusiones",
        "Hojas de registro científico, lápices y colores"
      ]
    },
    {
      "prop": "Que los niños y las niñas observen, comparen y describan características de los elementos o seres vivos participando como pequeños investigadores en «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Obtiene información sobre las características de los objetos y materiales que explora a través de sus sentidos (__EDAD__) en «__TITULO__», comunicando lo que aprendió.",
      "crit": [
        "Utiliza sus sentidos e instrumentos sencillos (lupas, goteros) para explorar en «__TITULO__».",
        "Compara semejanzas, diferencias o transformaciones en lo observado.",
        "Dibuja y explica con sus propias palabras el proceso de su descubrimiento."
      ],
      "evid": "Mesa de exploración sensorial/científica y cuaderno de campo ilustrado sobre «__TITULO__».",
      "preg": "¿Por qué sucede lo que observamos en «__TITULO__» y qué necesitaremos para averiguarlo?",
      "act": "Problematización: Observan muestras reales relacionadas con «__TITULO__» y formulan una pregunta problema.\nPlanteamiento de hipótesis: Proponen posibles respuestas basadas en sus saberes previos.\nElaboración del plan de acción: Organizan los pasos y materiales seguros para realizar la exploración.\nRecojo y registro de datos: Realizan la experiencia guiada anotando o dibujando sus observaciones.\nAnálisis de resultados: Revisan juntos los resultados para comprobar si coinciden con sus ideas previas.\nEstructuración del saber construido: Verbalizan con apoyo docente la explicación del fenómeno observado.\nEvaluación y comunicación: Exponen sus fichas de investigación a sus compañeros.",
      "rec": [
        "Maletín de explorador, binoculares y lupas",
        "Muestras reales para observación sensorial",
        "Cuadro comparativo en papelote",
        "Hojas bond, crayolas y plastilina"
      ]
    },
    {
      "prop": "Que los niños y las niñas comprueben sus ideas mediante la experimentación práctica y el cuidado del entorno durante la actividad «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Compara aspectos del objeto o fenómeno para comprobar su respuesta y expresa en forma oral o gráfica (__EDAD__) lo que hizo y aprendió en «__TITULO__».",
      "crit": [
        "Propone posibles respuestas ante la pregunta retadora de «__TITULO__».",
        "Sigue los pasos de la experiencia científica cuidando los materiales.",
        "Explica qué descubrió al finalizar la experiencia."
      ],
      "evid": "Demostración práctica en equipo y mural de conclusiones gráficas sobre «__TITULO__».",
      "preg": "¿Cómo podemos registrar los cambios que descubramos durante «__TITULO__»?",
      "act": "Problematización: Descubren una situación intrigante en «__TITULO__» que despierta su curiosidad científica.\nPlanteamiento de hipótesis: Dictan sus predicciones en un papelote de hipótesis.\nElaboración del plan de acción: Seleccionan instrumentos de observación y normas de cuidado.\nRecojo y registro de datos: Manipulan y observan atentamente, plasmando cambios mediante dibujos.\nAnálisis de resultados: Contrastan sus registros gráficos con lo que pensaban al inicio.\nEstructuración del saber construido: Elaboran una idea final clara acorde a su edad.\nEvaluación y comunicación: Presentan sus conclusiones en una breve rueda científica.",
      "rec": [
        "Caja sensorial decorada",
        "Recipientes, goteros, cucharas medidoras e insumos del experimento",
        "Papelote y plumones gruesos",
        "Hojas de aplicación y colores"
      ]
    },
    {
      "prop": "Que los niños y las niñas indaguen con asombro cómo funcionan o cambian los elementos de su ambiente a través del taller científico «__TITULO__» en el marco del proyecto «__PROYECTO__».",
      "des": "Propone acciones y el uso de materiales sencillos para buscar información (__EDAD__) sobre «__TITULO__», compartiendo sus registros con sus compañeros.",
      "crit": [
        "Participa activamente proponiendo ideas para explorar en «__TITULO__».",
        "Registra con dibujos o marcas la información obtenida.",
        "Muestra respeto y cuidado por la naturaleza y los materiales del aula."
      ],
      "evid": "Registro gráfico de observación paso a paso y exposición oral sobre «__TITULO__».",
      "preg": "¿Qué pregunta curiosa nos gustaría responder hoy experimentando en «__TITULO__»?",
      "act": "Problematización: Surgen preguntas a partir de un elemento natural o fenómeno de «__TITULO__».\nPlanteamiento de hipótesis: Comparten lo que creen que sucederá antes de experimentar.\nElaboración del plan de acción: Planifican cómo comprobar sus ideas paso a paso en equipo.\nRecojo y registro de datos: Ejecutan la indagación y registran lo que ven con marcas o dibujos.\nAnálisis de resultados: Conversan sobre los datos obtenidos y resuelven dudas.\nEstructuración del saber construido: Sintetizan el nuevo conocimiento en el mural del aula.\nEvaluación y comunicación: Comunican lo que descubrieron y cómo cuidaron los materiales.",
      "rec": [
        "Títere científico y sellos motivadores",
        "Materiales concretos de indagación por mesa",
        "Cartulinas, crayolas y plumones",
        "Mandiles o credenciales de investigadores"
      ]
    }
  ]
};

function normText(text) {
  return String(text || "")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
}

function getCompetenciaById(compId) {
  if (!compId) return null;
  const clean = String(compId).trim();
  return COMPETENCIAS_INICIAL.find((c) => c.id === clean) || null;
}

function inferCompetencia(titulo, taller = "", hintId = null) {
  if (hintId) {
    const found = getCompetenciaById(hintId);
    if (found) return found;
  }
  const tTitle = normText(titulo);
  const tTaller = normText(taller);
  let best = COMPETENCIAS_INICIAL[0];
  let bestScore = -1;

  for (const comp of COMPETENCIAS_INICIAL) {
    let score = 0;
    for (const kw of comp.keywords || []) {
      const nkw = normText(kw);
      const weight = kw.includes(" ") ? 2 : 1;
      if (tTitle.includes(nkw)) {
        score += weight * 3;
      } else if (tTaller.includes(nkw)) {
        score += weight;
      }
    }
    if (score > bestScore) {
      bestScore = score;
      best = comp;
    }
  }
  return best;
}

function contextualMomentsForTitle(titulo, nombreProyecto, compId, variant = 0) {
  const t = String(titulo || "").trim();
  const tl = normText(t);
  const proy = String(nombreProyecto || "nuestro proyecto").trim();
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;
  const hasAny = (arr) => arr.some((k) => tl.includes(normText(k)));

  if (hasAny(["iniciamos", "planificamos", "proyecto", "aventura", "elegimos", "negociacion"])) {
    const mots = [
      `La docente presenta un 'Cofre de Ideas' con láminas y un cartel en blanco de «${proy}», cantando una canción corta para despertar el interés sobre «${t}».`,
      `El títere 'Curiosín' llega con una pizarra mágica y fotografías de actividades divertidas para conversar sobre lo que haremos en «${t}».`,
      `Desplegamos un papelote colorido con signos de interrogación y pistas visuales que invitan a los niños a proponer ideas en «${t}».`,
      `Entonamos una rima de bienvenida con pandereta y abrimos un sobre gigante con imágenes disparadoras sobre «${t}».`
    ];
    const sabs = [
      `En asamblea preguntamos: ¿De qué tratará nuestro proyecto «${proy}»? ¿Qué actividades les gustaría realizar en «${t}»?`,
      `Conversamos en semicírculo: ¿Qué sabemos sobre «${t}»? ¿Cómo nos organizaremos para aprender y jugar todos juntos?`,
      `Con la dinámica de la pelota preguntona dialogamos: ¿Qué queremos descubrir esta semana en «${t}»?`,
      `Observando las láminas preguntamos: ¿Por qué será divertido «${t}»? ¿Qué materiales del aula necesitaremos?`
    ];
    const acts = [
      `1) Asamblea de planificación: Dialogamos sobre nuestras propuestas para «${t}» escuchando a cada compañero. 2) Cuadro planificador: Los niños dictan a la docente qué haremos, cómo lo haremos y qué necesitaremos en un papelote. 3) Dibujo de compromiso: Cada niño dibuja la actividad que más le ilusiona realizar y la pega en el mural.`,
      `1) Lluvia de ideas: Expresamos libremente nuestras opiniones y curiosidades sobre «${t}». 2) Elección democrática: Votamos con caritas felices o stickers para organizar las actividades del proyecto «${proy}». 3) Cartel grupal: Decoramos con nuestras huellas y dibujos el cartel inaugurador del proyecto.`,
      `1) Diálogo con tarjetas: Exploramos imágenes de juegos, cuentos y experimentos vinculados a «${t}». 2) Registro colectivo: Construimos juntos nuestro organizador visual anotando los aportes de los niños. 3) Socialización: Leemos en voz alta lo planificado y dibujamos nuestra idea favorita.`,
      `1) Rueda de propuestas: Usamos el micrófono mágico para que cada niño proponga una actividad en «${t}». 2) Mapa del proyecto: Armamos en la pizarra la ruta de aprendizaje con dibujos y palabras clave. 3) Expresión gráfica: Pintamos un banderín personal para decorar el mural de «${proy}».`
    ];
    const cies = [
      `En asamblea revisamos nuestro cuadro planificador: ¿Qué acordamos hoy en «${t}»? ¿Cómo nos sentimos al proponer nuestras ideas? Nos felicitamos con un fuerte aplauso.`,
      `Frente al mural comentamos: ¿Qué actividad de «${t}» les entusiasma más? ¿Escuchamos con respeto a nuestros amigos? Celebramos el inicio del proyecto.`,
      `Con el dado preguntón reflexionamos: ¿Qué planificamos hoy?, ¿Cómo participamos todos juntos? La docente valora cada aporte con afecto.`,
      `Observamos nuestros dibujos y dialogamos: ¿Para qué nos servirá lo que organizamos hoy en «${t}»? Nos despedimos cantando con alegría.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (hasAny(["cuento", "historia", "leemos", "lectura", "afiche", "cartel", "fabula", "relato", "imagenes"])) {
    const mots = [
      `La docente muestra un sobre misterioso que cubre la portada ilustrada de «${t}», acompañando con sonido de campanitas para despertar la curiosidad.`,
      `Abrimos el teatrino Kamishibai del aula con una cortina mágica para descubrir a los personajes de «${t}».`,
      `Un títere lector llega con una lupa gigante invitando a los niños a buscar pistas en las ilustraciones de «${t}».`,
      `Nos sentamos en la alfombra de lectura y descubrimos una caja literaria con siluetas de los personajes de «${t}».`
    ];
    const sabs = [
      `Observando las imágenes preguntamos: ¿Quiénes aparecen aquí? ¿De qué creen que tratará «${t}»?`,
      `Dialogamos antes de leer: ¿Qué observan en la portada de «${t}»? ¿Qué creen que pasará con los personajes?`,
      `Preguntamos al grupo: ¿Alguna vez han visto o escuchado algo parecido a «${t}»? Anotamos sus hipótesis en la pizarra.`,
      `Conversamos con curiosidad: ¿Qué mensaje nos traerá hoy «${t}»? ¿Cómo creen que terminará la historia?`
    ];
    const acts = [
      `1) Antes de la lectura: Observamos las ilustraciones de «${t}» y formulamos predicciones sobre el contenido. 2) Durante la lectura: Escuchamos el relato con entonación expresiva, haciendo pausas breves para comentar qué sucede en cada escena. 3) Después de la lectura: Ordenamos tarjetas secuenciales de la historia y dibujamos la parte que más nos gustó.`,
      `1) Exploración del texto: Identificamos imágenes y palabras clave en «${t}». 2) Lectura compartida: Seguimos la lectura con apoyo de láminas grandes, comprobando si nuestras hipótesis se cumplieron. 3) Expresión gráfica: Modelamos o dibujamos a nuestro personaje favorito y explicamos su enseñanza.`,
      `1) Anticipación: Describimos los detalles visuales de «${t}» en semicírculo. 2) Lectura interactiva: Participamos imitando gestos y sonidos de la historia mientras la docente guía la lectura. 3) Comprensión: Respondemos preguntas sobre lo leído y plasmamos el mensaje principal en una hoja.`,
      `1) Pistas visuales: Descubrimos los personajes y escenarios de «${t}». 2) Momento lector: Leemos juntos el texto iconoverbal señalando cada imagen con entusiasmo. 3) Reconstrucción: Con nuestras propias palabras narramos lo ocurrido y coloreamos la escena final.`
    ];
    const cies = [
      `En asamblea reflexionamos: ¿De qué trató «${t}»? ¿Qué enseñanza nos dejó hoy y cuál fue su parte favorita?`,
      `Compartimos nuestros dibujos de la lectura y dialogamos: ¿Qué aprendimos con «${t}»? ¿Cómo nos sentimos al escuchar el relato?`,
      `Con tarjetas de los personajes comentamos: ¿Qué fue lo que más nos gustó de «${t}»? Felicitamos la escucha atenta de todos.`,
      `En ronda literaria respondemos: ¿Se cumplieron nuestras ideas iniciales sobre «${t}»? ¿A quién le contaremos esta historia en casa?`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (hasAny(["escribimos", "creamos un cuento", "tarjeta", "carta", "invitacion", "vocal", "nombre", "nota", "mensaje"])) {
    const mots = [
      `La docente presenta un 'Buzón Mágico' con sobres de colores, letras grandes y plumones brillantes para elaborar juntos «${t}».`,
      `Sacamos el 'Dado Cuentacuentos' con figuras de personajes y lugares para inspirar nuestra creación en «${t}».`,
      `Un títere cartero visita el salón pidiendo ayuda a los niños para escribir y decorar «${t}».`,
      `Mostramos una maleta con letras móviles, carteles y plantillas decoradas para trabajar «${t}».`
    ];
    const sabs = [
      `Preguntamos en asamblea: ¿Para quién elaboraremos «${t}»? ¿Qué mensaje o historia queremos comunicar?`,
      `Conversamos: ¿Cómo podemos escribir o dibujar nuestras ideas en «${t}»? ¿Qué letras o trazos conocemos?`,
      `Dialogamos en grupo: ¿Qué necesitamos decir en «${t}» para que todos nos entiendan?`,
      `Observando los ejemplos preguntamos: ¿Alguna vez han hecho algo como «${t}»? ¿Cómo empezaremos hoy?`
    ];
    const acts = [
      `1) Planificación: Acordamos en un cuadro sencillo qué vamos a escribir en «${t}», para quién y con qué propósito. 2) Textualización: Los niños dictan sus ideas a la docente y escriben a su manera con trazos, grafismos o letras acompañados de dibujos. 3) Revisión y publicación: Leemos juntos nuestra producción, la decoramos y la exhibimos en el mural.`,
      `1) Lluvia de ideas: Elegimos el mensaje o personajes principales para «${t}». 2) Escritura espontánea: Cada niño diseña su hoja usando grafismos propios, letras móviles y colores, firmando con su nombre. 3) Socialización: Compartimos con nuestros amigos lo que escribimos en nuestra creación.`,
      `1) Organización del texto: Dialogamos sobre las partes que tendrá «${t}». 2) Producción creativa: Elaboramos el texto en papelote mediante dictado a la docente y plasmamos nuestros trazos y dibujos individuales. 3) Presentación: Colocamos nuestros trabajos terminados en la pizarra para leerlos en grupo.`,
      `1) Exploración sensorial: Practicamos trazos y letras clave en el aire y en bandejas para «${t}». 2) Elaboración: Escribimos a nuestra manera y decoramos con creatividad nuestro trabajo de «${t}». 3) Lectura grupal: Mostramos con orgullo el mensaje creado a toda la clase.`
    ];
    const cies = [
      `Observamos nuestras producciones y reflexionamos: ¿Qué escribimos hoy en «${t}»? ¿Para quién lo hicimos y cómo nos quedó?`,
      `En asamblea comentamos: ¿Cómo logramos crear «${t}»? ¿Qué fue lo que más nos gustó dibujar o escribir hoy?`,
      `Leemos juntos el mural final y preguntamos: ¿Qué aprendimos al elaborar «${t}»? Celebramos el esfuerzo de cada pequeño autor.`,
      `En semicírculo compartimos: ¿Cómo nos sentimos al expresar nuestras ideas por escrito en «${t}»? Nos damos un aplauso cariñoso.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (hasAny(["palmada", "silaba", "sonido", "rima", "adivinanza", "trabalengua", "cancion", "palabra"])) {
    const mots = [
      `La docente saca de una caja musical tarjetas ilustradas y una pandereta para jugar con el ritmo de las palabras en «${t}».`,
      `Presentamos una ruleta colorida de imágenes y un micrófono de juguete para divertirnos con «${t}».`,
      `Un títere cantor nos enseña un juego de palmas y voces con objetos reales del salón para iniciar «${t}».`,
      `Mostramos un televisor de cartón con láminas grandes que van pasando al compás de palmadas para «${t}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué figuras vemos en las tarjetas? ¿Cómo suenan estas palabras si las decimos con palmadas en «${t}»?`,
      `Dialogamos en ronda: ¿Qué palabras conocemos sobre este tema? ¿Cuáles suenan cortas o largas en «${t}»?`,
      `Conversamos: ¿Cómo podemos jugar con nuestra voz y nuestras palmas hoy en «${t}»?`,
      `Escuchando un ejemplo preguntamos: ¿Cuántos golpes de voz tiene esta palabra? ¿Se animan a descubrirlo en «${t}»?`
    ];
    const acts = [
      `1) Juego rítmico grupal: Observamos tarjetas ilustradas y pronunciamos sus nombres acompañando con palmadas y zapateos en «${t}». 2) Dinámica por equipos: Clasificamos imágenes en la pizarra según sus sonidos o cantidad de palmadas usando tapitas o círculos. 3) Registro gráfico: Dibujamos las figuras trabajadas y pintamos un círculo por cada palmada realizada.`,
      `1) Calentamiento vocal: Jugamos con ecos, ritmos y gestos divertidos preparándonos para «${t}». 2) Exploración con imágenes: Cada niño saca una tarjeta de la bolsa mágica y juega con el grupo a expresar su sonido o rima en «${t}». 3) Ficha creativa: Coloreamos y decoramos las palabras descubiertas hoy.`,
      `1) Ronda de palabras: En semicírculo giramos la ruleta y descubrimos las imágenes de «${t}». 2) Juego verbal activo: Saltamos dentro de aros o damos palmadas por cada sílaba/sonido de las palabras elegidas. 3) Socialización: Dibujamos nuestra palabra favorita y la compartimos en asamblea.`,
      `1) Escucha atenta: Descubrimos objetos reales del aula vinculados a «${t}». 2) Reto sonoro: En mesas jugamos con tarjetas léxicas, palmadas e instrumentos de percusión para resolver «${t}». 3) Expresión en hoja: Plasmamos mediante dibujos los elementos con los que jugamos.`
    ];
    const cies = [
      `En asamblea comentamos: ¿Con qué palabras jugamos hoy en «${t}»? ¿Fue fácil o difícil acompañarnos con palmadas?`,
      `Reflexionamos juntos: ¿Qué aprendimos hoy en «${t}»? ¿Cuál fue la palabra o juego que más les divirtió?`,
      `Mostrando nuestras fichas preguntamos: ¿Cómo descubrimos los sonidos en «${t}»? Felicitamos la participación de todos.`,
      `En círculo final dialogamos: ¿Qué hicimos primero y qué hicimos después en «${t}»? Nos despedimos con una rima alegre.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (compId === "mat_cantidad" || hasAny(["contamo", "contando", "cantidad", "coleccion", "numero", "seriamo", "agrupamo", "mayor", "menor", "mucho", "poco", "secuencia"])) {
    const mots = [
      `La docente presenta una 'Canasta Sorpresa' con tapitas, frutas de juguete, bloques y tarjetas numéricas para jugar en «${t}».`,
      `El títere 'Numerín' llega con varios envases y objetos mezclados pidiendo ayuda a los niños para resolver «${t}».`,
      `Cantamos una canción de conteo con los dedos y descubrimos sobre la mesa materiales coloridos preparados para «${t}».`,
      `Presentamos una alfombra de números y una caja con pompones y pinzas para iniciar el reto matemático de «${t}».`
    ];
    const sabs = [
      `Preguntamos al grupo: ¿Qué materiales observamos? ¿Cómo podemos ordenarlos, agruparlos o contarlos en «${t}»?`,
      `Dialogamos en asamblea: ¿Dónde habrá muchos y dónde habrá pocos? ¿Cómo resolveremos juntos «${t}»?`,
      `Conversamos: ¿De qué manera podemos saber cuántos elementos hay en cada grupo durante «${t}»?`,
      `Observando los objetos preguntamos: ¿Qué criterio usaremos hoy para ordenar o contar en «${t}»?`
    ];
    const acts = [
      `1) Vivenciación corporal: Jugamos en el centro del salón agrupándonos y contando con nuestro propio cuerpo al ritmo de la pandereta. 2) Manipulación de material concreto: En mesas, cada equipo utiliza tapitas, bloques, semillas y envases para resolver «${t}» comparando y contando colecciones. 3) Representación gráfica: Dibujamos en nuestra hoja las agrupaciones o series formadas y explicamos cuántos elementos contamos.`,
      `1) Juego motor matemático: Saltamos en aros o caminos numéricos contando en voz alta junto con nuestros amigos. 2) Exploración en equipos: Usamos bandejas clasificadoras, botones grandes y tarjetas para experimentar paso a paso «${t}». 3) Verbalización y dibujo: Plasmamos con crayolas lo realizado y comentamos cómo lo ordenamos.`,
      `1) Dinámica en patio/aula: Nos ordenamos en filas y grupos según las consignas lúdicas de «${t}». 2) Trabajo con material concreto: Manipulamos cubos encajables, palitos y siluetas para agrupar, seriar o contar en «${t}». 3) Cierre gráfico: Pegamos siluetas y dibujamos el resultado de nuestro reto matemático.`,
      `1) Reto corporal: Jugamos a 'Simón dice' formando colecciones rápidas con nuestros compañeros. 2) Laboratorio matemático: Con pompones de colores, vasitos y fichas concretas desarrollamos «${t}» ayudándonos en equipo. 3) Exposición: Mostramos nuestro dibujo matemático y verbalizamos qué descubrimos.`
    ];
    const cies = [
      `En asamblea reflexionamos: ¿Cómo contamos u ordenamos los materiales hoy en «${t}»? ¿Qué fue lo que más nos gustó hacer?`,
      `Compartiendo nuestros dibujos preguntamos: ¿Qué aprendimos hoy con los materiales concretos en «${t}»? ¿Cómo lo logramos?`,
      `Dialogamos en círculo: ¿Qué estrategia usamos para resolver «${t}»? ¿Compartimos los materiales con nuestros amigos?`,
      `Con ayuda de tarjetas comentamos: ¿Para qué nos sirve aprender a contar y ordenar como hicimos en «${t}»? Nos aplaudimos con alegría.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (compId === "mat_forma") {
    const mots = [
      `La docente muestra una 'Bolsa de Exploradores' con bloques geométricos, cintas y objetos del aula de distintas formas y tamaños para «${t}».`,
      `Desplegamos un 'Mapa del Tesoro del Salón' con flechas y figuras de colores que nos invitan a jugar en «${t}».`,
      `Presentamos un dado gigante con formas y posiciones espaciales para descubrir el reto del día en «${t}».`,
      `Con una caja táctil misteriosa, los niños tocan y adivinan qué formas u objetos usaremos hoy en «${t}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué formas o tamaños tienen estos objetos? ¿A qué cosas de nuestro salón se parecen en «${t}»?`,
      `Conversamos en semicírculo: ¿Dónde están ubicados estos elementos (cerca, lejos, arriba, abajo) para jugar a «${t}»?`,
      `Dialogamos: ¿Cómo podemos construir o desplazarnos usando las formas y caminos de «${t}»?`,
      `Observando el material preguntamos: ¿Cuáles son más largos, cortos, grandes o pequeños en «${t}»?`
    ];
    const acts = [
      `1) Vivencia espacial con el cuerpo: Recorremos caminos trazados con cinta en el piso y formamos figuras o posiciones con nuestro cuerpo. 2) Construcción con material concreto: En mesas manipulamos bloques geométricos, cajas, lanas y piezas de encaje para desarrollar «${t}». 3) Representación gráfica: Dibujamos o armamos un collage con las formas y ubicaciones exploradas hoy.`,
      `1) Circuito de orientación: Nos ubicamos dentro y fuera de aros, cerca y lejos de las mesas siguiendo consignas lúdicas de «${t}». 2) Exploración concreta: Comparan tamaños, formas y longitudes usando cintas, palitos bajalenguas y figuras para resolver «${t}». 3) Dibujo creativo: Trazan en su hoja lo construido y explican qué formas utilizaron.`,
      `1) Juego corporal en equipos: Caminamos sobre siluetas gigantes en el suelo reconociendo sus lados y curvas. 2) Taller con material concreto: Clasificamos y armamos construcciones creativas vinculadas a «${t}» asociándolas con objetos reales. 3) Socialización: Presentamos nuestras creaciones y dibujamos la figura que más nos gustó.`,
      `1) Dinámica del explorador: Seguimos pistas espaciales por el aula para encontrar las piezas de «${t}». 2) Manos a la obra: Usamos geoplanos, plastilina y bloques de madera para modelar las formas y posiciones de «${t}». 3) Registro en hoja: Pintamos y decoramos nuestra ficha espacial.`
    ];
    const cies = [
      `En asamblea comentamos: ¿Qué formas, tamaños o ubicaciones descubrimos hoy en «${t}»? ¿Cómo construimos nuestros trabajos?`,
      `Mostrando nuestros dibujos reflexionamos: ¿Qué aprendimos al explorar el espacio y los objetos en «${t}»? ¿Qué fue lo más divertido?`,
      `Dialogamos en ronda: ¿Qué materiales usamos para resolver «${t}»? ¿En qué objetos de casa o del aula vemos estas formas?`,
      `Celebramos nuestros logros preguntando: ¿Cómo trabajamos en equipo durante «${t}»? Nos despedimos con un fuerte aplauso.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (compId === "com_arte") {
    const mots = [
      `La docente ambienta el aula con una melodía alegre y abre un cofre artístico con pinturas, pañuelos e instrumentos para «${t}».`,
      `Nos colocamos mandiles de pequeños artistas y descubrimos una mesa llena de colores, texturas y materiales para crear en «${t}».`,
      `Escuchamos ritmos festivos con cajón y pandereta detrás de una cortina decorada para dar inicio a «${t}».`,
      `Abrimos el 'Baúl de la Creatividad' con accesorios, cintas y elementos plásticos preparados para «${t}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué materiales o sonidos descubrimos hoy? ¿Qué nos gustaría crear o expresar en «${t}»?`,
      `Conversamos en asamblea: ¿Cómo nos sentimos al escuchar esta música o ver estos colores para «${t}»?`,
      `Dialogamos: ¿De qué manera podemos combinar estos materiales artísticos en «${t}» cuidando el aula?`,
      `Preguntamos al grupo: ¿Qué pasos, trazos o diseños imaginan que podemos hacer juntos en «${t}»?`
    ];
    const acts = [
      `1) Exploración sensorial: Manipulamos libremente los materiales o escuchamos los ritmos sintiendo texturas, sonidos y colores de «${t}». 2) Creación y expresión artística: Desarrollamos con libertad y alegría «${t}» mediante la pintura, el baile, el canto o el collage creativo. 3) Galería y socialización: Exhibimos nuestras obras o presentaciones en un círculo festivo y comentamos lo que expresamos.`,
      `1) Asamblea artística: Observamos los insumos preparados y acordamos compartirlos con armonía. 2) Manos al arte: Cada niño experimenta combinando colores, técnicas gráfico-plásticas o movimientos rítmicos para dar vida a «${t}». 3) Exposición en mural: Colocamos nuestras creaciones en el panel del salón y valoramos el talento de cada compañero.`,
      `1) Despertar expresivo: Calentamos nuestras manos y cuerpo al compás de una canción motivadora. 2) Taller vivencial: En equipos creamos, decoramos o bailamos desarrollando paso a paso «${t}» con entusiasmo. 3) Círculo de apreciación: Compartimos cómo elaboramos nuestro proyecto artístico y cómo nos sentimos.`,
      `1) Contacto con los materiales: Descubrimos las posibilidades expresivas de las pinturas, papeles o instrumentos para «${t}». 2) Producción creativa: Plasmamos nuestra imaginación en «${t}» acompañados de música suave. 3) Cierre festivo: Presentamos con orgullo nuestro trabajo terminado a toda la clase.`
    ];
    const cies = [
      `En asamblea artística comentamos: ¿Cómo nos sentimos al expresarnos hoy en «${t}»? ¿Qué materiales o ritmos nos gustaron más?`,
      `Observando nuestra galería reflexionamos: ¿Qué creamos hoy en «${t}»? ¿Cómo cuidamos y compartimos los materiales?`,
      `En ronda final dialogamos: ¿Qué fue lo más hermoso de participar juntos en «${t}»? Nos brindamos un aplauso cariñoso.`,
      `Compartimos con alegría: ¿Qué le contaremos a nuestra familia sobre lo que creamos hoy en «${t}»?`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (compId === "ps_convive" || compId === "ps_identidad") {
    const mots = [
      `La docente presenta una breve dramatización con dos títeres amigos que aprenden a ayudarse y valorarse en «${t}».`,
      `Pasamos por el círculo la 'Caja del Espejo Mágico', donde cada niño descubre lo valioso y especial que es para «${t}».`,
      `Mostramos láminas grandes ilustradas sobre momentos de amistad, buen trato y colaboración vinculados a «${t}».`,
      `Entonamos una canción sobre la amistad y el respeto mientras descubrimos un mural en blanco para construir «${t}».`
    ];
    const sabs = [
      `Conversamos en asamblea: ¿Qué ocurrió con los títeres/imágenes? ¿Por qué es importante lo que veremos hoy en «${t}»?`,
      `Preguntamos al grupo: ¿Cómo nos sentimos cuando nos tratan con cariño y nos incluyen en «${t}»?`,
      `Dialogamos: ¿Qué cualidades nos hacen únicos y cómo podemos convivir en armonía durante «${t}»?`,
      `En semicírculo preguntamos: ¿Qué acuerdos o acciones de buen trato practicaremos hoy en «${t}»?`
    ];
    const acts = [
      `1) Diálogo y reflexión: Conversamos en asamblea sobre situaciones cotidianas del aula relacionadas con «${t}», identificando acciones de respeto y empatía. 2) Dinámica vivencial cooperativa: Participamos en un juego integrador por parejas y equipos donde nos ayudamos mutuamente y valoramos nuestras cualidades. 3) Compromiso y dibujo: Elaboramos un mural con nuestras huellas y dibujos asumiendo compromisos de buen trato.`,
      `1) Rueda de emociones y saberes: Cada niño expresa cómo se siente y qué piensa sobre «${t}» usando tarjetas o un muñeco portavoz. 2) Juego de convivencia: Realizamos desafíos cooperativos en el salón practicando la inclusión, los turnos y las palabras mágicas. 3) Creación simbólica: Decoramos corazones o siluetas con nuestro nombre para el panel de la amistad.`,
      `1) Observación de casos: Analizamos juntos láminas de convivencia sobre «${t}» proponiendo soluciones afectuosas. 2) Acción en equipo: Trabajamos unidos en una actividad práctica de colaboración y cuidado de nuestro espacio escolar. 3) Expresión gráfica: Dibujamos cómo practicamos el respeto con nuestros amigos hoy.`,
      `1) Asamblea del corazón: Reconocemos nuestras cualidades y las de nuestros compañeros en torno a «${t}». 2) Vivencia grupal: Compartimos una dinámica festiva de integración donde todos tienen un rol importante. 3) Cartel del aula: Estampamos nuestras manitos alrededor de los acuerdos aprendidos.`
    ];
    const cies = [
      `En círculo reflexionamos: ¿Qué aprendimos hoy sobre el buen trato y la convivencia en «${t}»? ¿Cómo nos sentimos al trabajar unidos?`,
      `Observando nuestro mural comentamos: ¿Qué compromiso asumimos hoy en «${t}»? ¿Por qué todos somos importantes en el salón?`,
      `Dialogamos con afecto: ¿Qué fue lo que más nos gustó compartir con nuestros compañeros en «${t}»? Nos damos un abrazo grupal.`,
      `En asamblea final respondemos: ¿Cómo practicaremos en el aula y en casa lo aprendido hoy en «${t}»?`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (compId === "psico_motricidad") {
    const mots = [
      `En la sala o patio, realizamos un calentamiento divertido con música rítmica y descubrimos los aros, conos y colchonetas para «${t}».`,
      `La docente agita una pandereta mágica: caminamos lento como tortugas y saltamos como conejitos preparándonos para «${t}».`,
      `Desplegamos cintas y telas multicolores en el patio invitando a los niños a mover todo el cuerpo en «${t}».`,
      `Iniciamos con un cuento motor corto imitando movimientos de animales aventureros rumbo a «${t}».`
    ];
    const sabs = [
      `Preguntamos: ¿Qué movimientos podemos hacer con nuestro cuerpo en este circuito de «${t}»? ¿Cómo nos cuidaremos al jugar?`,
      `Dialogamos en ronda: ¿Qué partes de nuestro cuerpo moveremos hoy en «${t}»? Recordamos nuestros acuerdos de seguridad.`,
      `Conversamos: ¿Cómo podemos mantener el equilibrio y coordinar nuestros pasos usando los materiales de «${t}»?`,
      `Observando las estaciones preguntamos: ¿De qué formas creativas podemos pasar por cada reto de «${t}»?`
    ];
    const acts = [
      `1) Expresividad motriz: Recorremos libremente y en circuito las estaciones de equilibrio, saltos en aros, reptado y lanzamientos desarrollando «${t}». 2) Relajación y vuelta a la calma: Recostados en colchonetas respiramos suave como un globo que se infla y desinfla escuchando música instrumental. 3) Representación gráfico-plástica: En hojas dibujamos o modelamos con plastilina el movimiento que más disfrutamos.`,
      `1) Juego motor activo: Experimentamos desplazamientos a distintas velocidades, giros y coordinación corporal con pelotas y cintas en «${t}». 2) Respiración consciente: Sentados en círculo sentimos los latidos de nuestro corazón y relajamos brazos y piernas. 3) Dibujo vivencial: Plasmamos con crayolas cómo se movió nuestro cuerpo hoy.`,
      `1) Circuito de aventuras: Superamos con autonomía túneles, líneas de piso y obstáculos suaves preparados para «${t}». 2) Momento de calma: Realizamos estiramientos suaves acompañados del sonido de una plumita o campana. 3) Socialización gráfica: Dibujamos la estación favorita del circuito y la mostramos al grupo.`,
      `1) Dinámica corporal cooperativa: Jugamos con telas, aros y caminos motores ayudándonos entre amigos en «${t}». 2) Relajación sensorial: Cerramos los ojos unos instantes escuchando sonidos suaves de la naturaleza. 3) Expresión en papel: Representamos mediante el dibujo nuestra aventura motriz.`
    ];
    const cies = [
      `En asamblea comentamos: ¿Qué movimientos realizamos hoy en «${t}»? ¿Cómo se sintió nuestro cuerpo al jugar y al relajarnos?`,
      `Mostrando nuestros dibujos preguntamos: ¿Qué estación del juego motriz «${t}» les gustó más y cómo cuidamos a nuestros amigos?`,
      `Reflexionamos juntos: ¿Qué partes de nuestro cuerpo usamos hoy en «${t}»? Felicitamos la energía y el respeto de todos.`,
      `En círculo final dialogamos: ¿Qué reto motriz logramos superar hoy en «${t}»? Nos despedimos con un aplauso alegre.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  if (compId === "cyt_indaga") {
    const mots = [
      `La docente se pone lentes de 'Científica Curiosa' y presenta una bandeja con lupas, envases y elementos reales para investigar «${t}».`,
      `Llega al salón el 'Maletín del Explorador' con muestras naturales y una pregunta misteriosa sobre «${t}».`,
      `Mostramos una caja sensorial donde los niños tocan y huelen pistas antes de descubrir el experimento de «${t}».`,
      `Un títere investigador presenta recipientes transparentes e insumos seguros invitando a descubrir qué ocurrirá en «${t}».`
    ];
    const sabs = [
      `Preguntamos en asamblea: ¿Qué observamos en la mesa? ¿Qué creen que pasará si experimentamos hoy en «${t}»?`,
      `Dialogamos: ¿Qué sabemos acerca de estos elementos de «${t}»? Anotamos las hipótesis de los niños en un papelote.`,
      `Conversamos con curiosidad: ¿Por qué ocurrirá este fenómeno en «${t}»? ¿Cómo podemos comprobarlo?`,
      `Preguntamos al grupo: ¿Qué materiales e instrumentos usaremos para investigar «${t}» como pequeños científicos?`
    ];
    const acts = [
      `1) Formulación de hipótesis: Planteamos la pregunta investigable sobre «${t}» y registramos las predicciones de los niños en la pizarra. 2) Experimentación y observación: En equipos exploran los materiales con lupas y recipientes, observando atentamente los cambios, texturas o reacciones. 3) Registro y conclusiones: Comparamos lo ocurrido con nuestras ideas iniciales y dibujamos el antes y después en nuestra ficha científica.`,
      `1) Problematización: Observamos de cerca las muestras de «${t}» y proponemos cómo investigarlas. 2) Acción experimental: Manipulamos paso a paso los insumos en nuestras mesas registrando colores, formas o transformaciones. 3) Comunicación de hallazgos: Exponemos nuestros dibujos explicando qué descubrimos hoy.`,
      `1) Pregunta curiosa: Dialogamos sobre nuestras dudas e ideas previas en torno a «${t}». 2) Exploración sensorial y científica: Usamos instrumentos sencillos para experimentar y comprobar nuestras hipótesis en equipo. 3) Conclusión gráfica: Elaboramos un mural con los resultados de nuestra indagación.`,
      `1) Predicciones en equipo: Anticipamos qué sucederá con los materiales de «${t}». 2) Manos a la ciencia: Realizamos la experiencia práctica guiada por la docente observando cada detalle con asombro. 3) Socialización: Dibujamos nuestro descubrimiento y recibimos una estrellita de investigadores.`
    ];
    const cies = [
      `En asamblea científica reflexionamos: ¿Qué descubrimos hoy al investigar «${t}»? ¿Se cumplieron nuestras hipótesis iniciales?`,
      `Mostrando nuestras fichas comentamos: ¿Qué pasos seguimos en el experimento de «${t}»? ¿Qué fue lo que más nos sorprendió?`,
      `Dialogamos en círculo: ¿Cómo usamos las lupas y materiales hoy en «${t}»? ¿Qué le contaremos en casa sobre este descubrimiento?`,
      `Concluimos preguntando: ¿Por qué fue importante observar y experimentar en «${t}»? Nos aplaudimos como grandes investigadores.`
    ];
    return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
  }

  const mots = [
    `La docente presenta una 'Caja Sorpresa' con láminas grandes y objetos reales relacionados con «${t}», invitando a descubrirlos con una adivinanza.`,
    `Presentamos el 'Micrófono Mágico' y una ruleta de imágenes sobre «${t}» para motivar la participación de todos en asamblea.`,
    `Un peluche viajero llega al salón con fotografías y tarjetas curiosas para abrir la conversación acerca de «${t}».`,
    `Mostramos un mural ilustrado cubierto con pistas de colores que los niños van destapando para descubrir el tema «${t}».`
  ];
  const sabs = [
    `En semicírculo preguntamos: ¿Qué observamos en las imágenes? ¿Qué sabemos o hemos vivido acerca de «${t}»?`,
    `Dialogamos con el grupo: ¿Por qué será importante conversar hoy sobre «${t}»? ¿Qué ideas quieren compartir?`,
    `Con la pelota preguntona conversamos: ¿Qué experiencias tenemos sobre «${t}»? Anotamos sus aportes en un papelote.`,
    `Preguntamos con entusiasmo: ¿Qué nos gustaría aprender y dialogar hoy en «${t}»?`
  ];
  const acts = [
    `1) Antes del diálogo: Nos organizamos en semicírculo, recordamos escuchar con atención al compañero y observamos las láminas de «${t}». 2) Durante el diálogo: Cada niño expresa espontáneamente sus ideas, vivencias y propuestas sobre «${t}», mientras la docente las registra con dibujos sencillos en un organizador visual. 3) Después del diálogo: Dibujamos en una hoja lo que más nos gustó conversar hoy y lo exponemos al grupo.`,
    `1) Apertura en asamblea: Exploramos los materiales y tarjetas disparadoras de «${t}». 2) Intercambio oral: Usando el micrófono mágico, comentamos por turnos nuestras opiniones, preguntas y experiencias sobre «${t}» en un clima de confianza. 3) Representación gráfica: Plasmamos con crayolas nuestra idea principal para el mural del salón.`,
    `1) Observación guiada: Describimos las escenas presentadas sobre «${t}» en la pizarra. 2) Dinámica comunicativa: Participamos en juegos de expresión oral y diálogo grupal construyendo juntos un mapa de ideas sobre «${t}». 3) Socialización: Presentamos brevemente nuestro dibujo a los amigos de nuestra mesa.`,
    `1) Preparación: Acordamos levantar la mano y esperar nuestro turno para hablar sobre «${t}». 2) Rueda de conversación: Compartimos saberes y anécdotas vinculadas a «${t}» apoyándonos en gestos y vocabulario cotidiano. 3) Cierre gráfico: Decoramos nuestra ficha temática y leemos juntos las ideas del papelote.`
  ];
  const cies = [
    `En asamblea reflexionamos: ¿Sobre qué conversamos hoy en «${t}»? ¿Cómo nos sentimos al expresar nuestras ideas y escuchar a los amigos?`,
    `Observando nuestro papelote preguntamos: ¿Qué aprendimos hoy con los aportes de todos en «${t}»? ¿Qué fue lo que más nos gustó?`,
    `En ronda final comentamos: ¿Por qué fue importante dialogar sobre «${t}»? La docente felicita con afecto la participación del grupo.`,
    `Con el dado de la reflexión respondemos: ¿Qué hicimos hoy en «${t}» y qué le contaremos a nuestra familia al llegar a casa?`
  ];
  return { mot: mots[v], sab: sabs[v], act: acts[v], cie: cies[v] };
}

function contextualTallerForTitle(tallerTitulo, edad = "4 años", variant = 0) {
  const t = String(tallerTitulo || "").trim();
  if (!t) return { inicio: "", desarrollo: "", cierre: "", bloque: "" };
  const tl = normText(t);
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;
  const hasAny = (arr) => arr.some((k) => tl.includes(normText(k)));

  let inicios, desarrollos, cierres;

  if (hasAny(["figura", "geometric", "forma", "circulo", "cuadrado", "triangulo"])) {
    inicios = [
      `INICIO: La docente canta una canción corta que represente al Círculo (que rueda como el sol) y al Cuadrado (que tiene cuatro lados).\nLa docente saca de una bolsa mágica, figuras grandes de círculo y cuadrado.\nCuento/Canción, Figuras grandes de círculo y cuadrado. Pregunta ¿Conocen estas figuras? ¿Cómo se llama esta (círculo)? ¿Y esta (cuadrado)? ¿Qué cosas en nuestra aula se parecen a un círculo? ¿Y a un cuadrado?\nHoy vamos a jugar con estas formas. Vamos a tocarlas, a nombrarlas y a buscar todo lo que se les parezca. ¡Seremos detectives de formas!`,
      `INICIO: La docente entona una rima musical sobre las formas geométricas mientras muestra un cofre colorido para el taller «${t}».\nSaca del cofre siluetas grandes de círculo, cuadrado y triángulo de colores vivos.\nPregunta al grupo: ¿Cómo se llaman estas figuras? ¿Cuántas esquinas o lados tienen? ¿Qué juguetes del salón tienen estas formas?\nHoy participaremos en el taller «${t}»: exploraremos las figuras, las clasificaremos y construiremos creaciones divertidas.`,
      `INICIO: Con ayuda de un títere explorador y una pandereta, cantamos la canción de las formas para iniciar «${t}».\nLa docente presenta en la alfombra figuras gigantes de microporoso.\nDialogamos: ¿Qué diferencias observan entre la figura que rueda y la que tiene lados rectos? ¿Dónde las hemos visto antes?\n¡Hoy jugaremos a clasificar, agrupar y armar figuras creativas con todo nuestro equipo!`,
      `INICIO: La docente presenta una 'Caja Sensorial de las Formas' e invita a descubrir qué objetos guarda para «${t}».\nAl sacar las figuras grandes, cantamos una melodía corta describiendo sus bordes y colores.\nPregunta: ¿Qué figura es esta? ¿Qué objetos de nuestra aula o lonchera tienen la misma forma?\nHoy vamos a divertirnos en «${t}» tocando, agrupando y creando figuras en equipo.`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan sets de figuras pequeñas (círculos, cuadrados y algún triángulo) a cada niño o grupo pequeño. ¡Jueguen libremente con las formas! Tóquenlas, volteen, pónganlas una encima de la otra, construyan.\nLa docente observa y fomenta la verbalización: ¿Qué estás tocando? ¿Esa es redonda o tiene puntas?\nLa docente dirige la actividad hacia la clasificación, usando las siluetas grandes en el piso:\na) Identificación de la Figura: ¡Solo vamos a buscar los CÍRCULOS! ¡Rápidos, círculos, círculos! Pongan todos sus círculos en la silueta grande del círculo. (Se refuerza el nombre y la forma).\nb) Identificación del Cuadrado: Se repite la acción con el CUADRADO.\nc) Asociación al Entorno: Ahora, busquen un objeto en el aula que sea un cuadrado (ej. un libro, una caja) y pónganlo en el clasificador de cuadrados.\nSe revisa lo que se logró: ¡Miren qué bien lo hicieron! ¡Aquí tenemos todos los círculos y aquí todos los cuadrados!\nCon las figuras grandes, la docente y los niños construyen un robot o una casa en la pizarra, nombrando cada figura que utilizan.`,
      `DESARROLLO: Se reparten bandejas con piezas geométricas de distintos tamaños y colores a cada mesa para desarrollar «${t}». Los niños manipulan y exploran libremente sus bordes.\nLa docente acompaña preguntando: ¿Cuántos lados tiene la pieza que elegiste? ¿Qué podemos armar si las juntamos?\nLuego organizamos el juego guiado en el centro del salón:\na) Reconocimiento y Agrupación: A la señal de la pandereta, agrupamos todas las figuras redondas dentro del aro amarillo nombrando su forma.\nb) Clasificación por Lados: Ubicamos los cuadrados y triángulos en sus siluetas correspondientes comparando sus esquinas.\nc) Búsqueda de Detectives: Cada niño relaciona su figura con un objeto real del aula (reloj, ventana, bloque, mesa) y lo muestra al grupo.\nRevisamos juntos nuestras colecciones celebrando los aciertos de cada equipo.\nFinalmente, armamos en un papelote un tren o cohete colectivo combinando las figuras geométricas trabajadas.`,
      `DESARROLLO: Cada niño recibe bloques lógicos, cintas y figuras de cartulina para explorar libremente en «${t}».\nLa docente motiva el diálogo: ¿Cómo se siente el borde de esta figura? ¿Cuál es más grande o pequeña?\nPasamos a la dinámica grupal con caminos y siluetas en el piso:\na) Exploración de la primera forma: Caminamos sobre el contorno del CÍRCULO gigante y colocamos dentro todas las fichas circulares.\nb) Exploración de la segunda forma: Recorremos las líneas rectas del CUADRADO y agrupamos las piezas de cuatro lados iguales.\nc) Relación con objetos cotidianos: Identificamos en el salón objetos que tengan estas formas y los asociamos con nuestras tarjetas.\nVerificamos en asamblea cómo quedaron clasificadas todas las figuras.\nEn parejas construyen un paisaje, casita o personaje pegando figuras geométricas en su hoja.`,
      `DESARROLLO: Entregamos piezas de tangram infantil y siluetas geométricas para que los niños jueguen y armen libremente en «${t}».\nLa docente observa y pregunta: ¿Qué figuras estás combinando? ¿Cuál tiene líneas curvas y cuál tiene puntas?\nRealizamos la actividad estructurada por estaciones:\na) Estación de Círculos: Seleccionan y encajan todos los círculos según su tamaño verbalizando su nombre.\nb) Estación de Cuadrados y Triángulos: Clasifican las figuras de lados rectos colocándolas en el tablero del aula.\nc) Conexión con el Aula: Nombran objetos del entorno escolar que coinciden con cada silueta del clasificador.\nObservamos el tablero completo y aplaudimos el trabajo de los equipos.\nEntre todos armamos una figura creativa gigante en la pizarra mencionando cada forma utilizada.`
    ];
    cierres = [
      `CIERRE: ¿Qué figura te gustó más, el círculo o el cuadrado? ¿Qué construiste con las figuras? ¿Fue fácil o difícil encontrar las formas en el aula?`,
      `CIERRE: ¿Qué figuras descubrimos hoy en el taller «${t}»? ¿Qué personaje o construcción armamos juntos en la pizarra? ¿Cómo nos sentimos al jugar?`,
      `CIERRE: ¿Cuál fue tu forma favorita durante «${t}»? ¿Qué objetos del salón se parecían a nuestras figuras? Ordenamos los materiales cantando.`,
      `CIERRE: ¿Cómo agrupamos las figuras hoy en «${t}»? ¿Qué fue lo más divertido de ser detectives de formas? Nos felicitamos con un fuerte aplauso.`
    ];
  } else if (hasAny(["chef", "receta", "cocina", "brocheta", "fruta", "ensalada", "preparamos", "alimento", "nutritiv"])) {
    inicios = [
      `INICIO: La docente recibe a los niños con gorrito de cocinero y canta una canción corta sobre los alimentos ricos y saludables para iniciar el taller «${t}».\nLa docente saca de una canasta cubierta con un mantel mágico los ingredientes, utensilios seguros y un recetario ilustrado.\nPregunta: ¿Conocen estos ingredientes? ¿Qué colores, aromas y formas tienen? ¿Qué creen que prepararemos hoy como pequeños chefs?\nHoy vamos a participar en «${t}»: nos lavaremos las manos, seguiremos los pasos de la receta y prepararemos algo delicioso.`,
      `INICIO: Con una canción alegre del 'Mini Chef', la docente presenta en asamblea una bandeja sorpresa con los insumos para «${t}».\nMostramos en la pizarra el cartel con pictogramas de la receta del día.\nDialogamos: ¿Qué ingredientes observamos? ¿Por qué es importante lavarnos bien las manos antes de preparar alimentos?\n¡Hoy seremos grandes cocineros en «${t}», combinando sabores, colores y contando cada ingrediente!`,
      `INICIO: Un títere cocinero visita el aula con su cucharón y una caja de ingredientes frescos para el taller «${t}».\nLos niños observan y huelen los insumos mientras leemos las imágenes del recetario.\nPregunta: ¿Qué ingrediente va primero? ¿Qué utensilios utilizaremos con cuidado?\nHoy prepararemos paso a paso «${t}» trabajando con higiene, orden y alegría.`,
      `INICIO: Nos colocamos nuestros mandiles y gorros de chef cantando una rima corta para comenzar «${t}».\nLa docente descubre los recipientes con ingredientes sobre la mesa principal.\nPregunta: ¿De qué color y textura es cada ingrediente? ¿Han preparado algo parecido en casa?\n¡Manos limpias y listas para crear y degustar en nuestro taller «${t}»!`
    ];
    desarrollos = [
      `DESARROLLO: Con las manos limpias, se entregan platos, utensilios seguros e ingredientes por mesa para desarrollar «${t}». Los niños observan sus colores, olores y texturas.\nLa docente acompaña y fomenta la verbalización: ¿Qué ingrediente estás tomando? ¿Es suave, dulce, grande o pequeño?\nLa docente guía la preparación paso a paso siguiendo el cartel de la receta:\na) Reconocimiento y Selección: Identificamos y seleccionamos los ingredientes limpios colocándolos en orden sobre nuestra bandeja.\nb) Preparación y Combinación: Pelamos, trozamos o ensartamos con cuidado cada porción siguiendo la secuencia y contando las cantidades.\nc) Presentación Creativa: Decoramos nuestro plato de forma divertida y dejamos limpia y ordenada nuestra mesa de trabajo.\nSe revisa lo que logramos: ¡Miren qué coloridos y apetitosos quedaron nuestros platos de hoy!\nEn asamblea agradecemos los alimentos y degustamos juntos nuestra preparación compartiendo con alegría.`,
      `DESARROLLO: Cada equipo recibe sus recipientes e insumos para elaborar «${t}» respetando los acuerdos de higiene y cuidado.\nLa docente conversa con las mesas: ¿Cuántos trozos pusiste? ¿Qué sabor y color tiene este alimento?\nSeguimos la secuencia práctica del taller:\na) Paso 1 - Alistamos los insumos: Nombramos cada ingrediente del recetario y verificamos que todos tengan sus utensilios.\nb) Paso 2 - Manos a la receta: Combinamos, mezclamos o armamos nuestra preparación de «${t}» con autonomía.\nc) Paso 3 - Decoración y degustación: Presentamos nuestra creación culinaria, limpiamos nuestro espacio y compartimos la degustación.\nCelebramos lo bien que siguieron cada indicación de la receta.\nLos niños comentan con entusiasmo los sabores y texturas que descubrieron al probar su preparación.`,
      `DESARROLLO: Se distribuyen los ingredientes y utensilios infantiles en cada mesa para iniciar la experiencia de «${t}».\nLa docente motiva a describir lo que hacen: ¿Qué estás mezclando primero? ¿Cómo huele nuestra preparación?\nDesarrollamos la actividad en tres momentos guiados:\na) Exploración sensorial: Observan colores, formas y aromas de los ingredientes naturales.\nb) Elaboración paso a paso: Siguen los pictogramas de la receta para armar «${t}» con coordinación y cuidado.\nc) Compartir saludable: Muestran su plato terminado a sus compañeros y disfrutan juntos de lo preparado.\nFelicitamos el orden, la limpieza y la colaboración de todos los pequeños chefs.\nDibujan o comentan en la pizarra los ingredientes que utilizaron hoy.`,
      `DESARROLLO: Con nuestros gorros puestos, recibimos los materiales e insumos del taller «${t}».\nLa docente pregunta mientras acompaña: ¿Qué paso sigue ahora según nuestra receta ilustrada?\nAvanzamos ordenadamente en la preparación:\na) Identificación de ingredientes: Nombramos y agrupamos los insumos que necesitamos en nuestro plato.\nb) Acción de mini chefs: Preparamos con cuidado y creatividad «${t}», ayudándonos entre compañeros de mesa.\nc) Orden y degustación: Guardamos los utensilios, limpiamos las mesas y saboreamos con alegría lo preparado.\nObservamos el resultado final destacando la participación autónoma de cada niño y niña.\nBrindamos un aplauso grupal a todos los cocineros del salón.`
    ];
    cierres = [
      `CIERRE: ¿Qué ingrediente te gustó más en «${t}»? ¿Qué pasos seguimos para prepararlo? ¿Fue fácil o difícil ser mini chefs hoy?`,
      `CIERRE: ¿Cómo nos sentimos preparando «${t}»? ¿Qué sabores y colores descubrimos? ¿Con quién prepararemos esta receta en casa?`,
      `CIERRE: ¿Qué hicimos primero y qué hicimos al final en «${t}»? ¿Por qué fue importante lavarnos las manos? Ordenamos el aula con alegría.`,
      `CIERRE: ¿Qué fue lo que más disfrutaste del taller «${t}»? ¿Te gustó compartir con tus amigos? Nos despedimos con un fuerte aplauso.`
    ];
  } else if (hasAny(["vocal", "letra", "nombre", "trazo", "rima", "cuento", "lectura", "palabra"])) {
    inicios = [
      `INICIO: La docente canta una canción rítmica corta y presenta una 'Maleta Mágica' con siluetas grandes e imágenes para el taller «${t}».\nSaca de la maleta tarjetas ilustradas y letras/siluetas en relieve.\nPregunta: ¿Conocen este sonido o imagen? ¿Cómo empieza esta palabra? ¿Qué objetos o nombres de amigos del aula se relacionan con «${t}»?\nHoy vamos a jugar con los sonidos, trazos e imágenes: ¡los tocaremos, los nombraremos y crearemos con alegría!`,
      `INICIO: Con ayuda de un títere lector y una pandereta, entonamos una rima divertida alusiva a «${t}».\nLa docente muestra en la pizarra figuras grandes y carteles coloridos del taller.\nDialogamos: ¿Qué observamos en las láminas? ¿Cómo suena cuando lo pronunciamos todos juntos?\n¡Hoy seremos exploradores de palabras y trazos en nuestro taller «${t}»!`,
      `INICIO: La docente abre un sobre gigante decorado con estrellas que trae las pistas visuales de «${t}».\nCantamos una melodía corta acompañando con palmadas rítmicas.\nPregunta al grupo: ¿Qué imágenes empiezan igual? ¿Cómo podemos trazar su forma en el aire con nuestro dedito?\nHoy jugaremos en equipo a descubrir, clasificar y decorar en «${t}».`,
      `INICIO: Nos reunimos en semicírculo frente al cartel interactivo del taller «${t}».\nLa docente saca de una caja sorpresa objetos reales y tarjetas grandes.\nPregunta: ¿Cómo se llama cada objeto? ¿Qué tienen en común? ¿Quién se anima a señalarlo?\n¡Vamos a divertirnos explorando y creando juntos en «${t}»!`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan tarjetas ilustradas, letras móviles y bandejas sensoriales a cada mesa para explorar libremente en «${t}».\nLa docente observa y fomenta la verbalización: ¿Qué imagen tienes ahí? ¿Cómo suena al inicio y qué forma tiene su trazo?\nLa docente guía la actividad lúdica en tres pasos:\na) Vivenciación y Sonido: Pronunciamos juntos las palabras clave de «${t}» y trazamos su forma gigante en el aire y en el piso.\nb) Clasificación con Imágenes: Buscamos entre las tarjetas todas las figuras que corresponden al tema y las ubicamos en la silueta grande de la pizarra.\nc) Asociación y Creación: Relacionamos lo aprendido con nombres u objetos del aula y decoramos nuestra ficha con bolitas de papel crepé, plastilina o crayolas.\nSe revisa lo que se logró: ¡Miren cuántas palabras e imágenes descubrimos y qué lindos quedaron nuestros trabajos!\nCon las tarjetas grandes armamos juntos un mural colectivo en la pizarra nombrando cada elemento.`,
      `DESARROLLO: Cada niño recibe material concreto (plastilina, lanas, tarjetas y plantillas) para experimentar en «${t}».\nLa docente acompaña preguntando: ¿Cómo estás formando tu trazo o figura? ¿Qué palabras recuerdas?\nDesarrollamos la secuencia guiada del taller:\na) Reconocimiento táctil: Recorremos con el dedo índice las siluetas en relieve y bandejas con sémola.\nb) Juego de agrupación: Agrupamos en el panel del salón las imágenes que pertenecen a «${t}».\nc) Producción gráfica: Modelamos con plastilina o decoramos con témperas y colores nuestra creación del día.\nObservamos el panel terminado y aplaudimos los logros de cada grupo.\nSocializamos en asamblea las palabras e imágenes aprendidas.`,
      `DESARROLLO: Repartimos juegos de tarjetas, sellos y hojas creativas en cada grupo pequeño para trabajar «${t}».\nLa docente motiva el diálogo: ¿Qué figura encontraste? ¿A qué palabra del salón se parece?\nOrganizamos la dinámica paso a paso:\na) Identificación sonora y visual: Reconocemos el sonido y la forma principal jugando con palmadas.\nb) Búsqueda rápida: Cada equipo selecciona las imágenes correctas y las pega dentro del cartel clasificador.\nc) Decoración artística: Pintamos y trazamos en nuestra hoja aplicando técnicas gráfico-plásticas.\nRevisamos en plenaria todas las tarjetas clasificadas.\nColocamos nuestras hojas decoradas en el mural exhibidor del aula.`,
      `DESARROLLO: Se entregan materiales lúdicos y tarjetas léxicas por mesa para explorar «${t}».\nLa docente fomenta la participación: ¿Qué descubriste en tu tarjeta? ¿Cómo lo representamos?\nRealizamos las tres acciones del taller:\na) Juego en el piso: Caminamos sobre el trazo o silueta gigante dibujada con cinta en el salón.\nb) Asociación de tarjetas: Emparejamos cada símbolo o palabra con su ilustración correspondiente.\nc) Expresión personal: Decoramos libremente nuestra plantilla con crayolas, stickers y papel lustre.\nVerificamos juntos lo aprendido celebrando con entusiasmo.\nLeemos en coro el cartel completo que armamos en la pizarra.`
    ];
    cierres = [
      `CIERRE: ¿Qué fue lo que más te gustó del taller «${t}»? ¿Qué palabras o figuras descubrimos hoy? ¿Fue fácil o difícil encontrarlas en el aula?`,
      `CIERRE: ¿Cómo decoraste tu trabajo en «${t}»? ¿Qué sonidos o trazos practicamos juntos? Guardamos los materiales en orden.`,
      `CIERRE: ¿Qué imagen te gustó más durante «${t}»? ¿Qué le contarás en casa sobre lo que hiciste hoy? Nos damos un aplauso.`,
      `CIERRE: ¿Cómo trabajamos en equipo durante «${t}»? ¿Qué aprendimos con las tarjetas y juegos? Felicitamos a todos con cariño.`
    ];
  } else if (hasAny(["danza", "baile", "musica", "ritmo", "psicomot", "motor", "cuerpo", "movimiento", "circuito", "juego"])) {
    inicios = [
      `INICIO: La docente invita a los niños a formar una ronda y canta una canción dinámica de calentamiento para iniciar el taller «${t}».\nSaca de un baúl colorido pañuelos, cintas, aros o instrumentos de percusión.\nPregunta: ¿Conocen estos materiales? ¿Qué movimientos o sonidos podemos hacer con ellos? ¿Cómo cuidaremos nuestro cuerpo y el de nuestros amigos al movernos?\nHoy vamos a disfrutar del taller «${t}»: nos moveremos al ritmo de la música, jugaremos en equipo y expresaremos toda nuestra alegría.`,
      `INICIO: Escuchamos una melodía alegre y descubrimos en el centro del espacio los materiales preparados para «${t}».\nLa docente muestra cómo suenan o se mueven las cintas, aros y panderetas.\nPregunta al grupo: ¿Cómo podemos desplazarnos cuando la música suena rápido o lento? ¿Qué acuerdos de cuidado respetaremos?\n¡Hoy participaremos con entusiasmo y energía en «${t}»!`,
      `INICIO: Con una canción de expresión corporal despertamos brazos, piernas y cabeza para comenzar «${t}».\nLa docente presenta una bolsa mágica con implementos rítmicos y motores.\nDialogamos: ¿Qué juegos o pasos podemos crear hoy con estos materiales?\n¡Vamos a movernos, bailar y jugar todos juntos en «${t}»!`,
      `INICIO: Nos reunimos en asamblea en el patio o sala despejada para dar inicio a «${t}».\nLa docente toca la pandereta con distintos ritmos y muestra los elementos del taller.\nPregunta: ¿Qué partes del cuerpo moveremos hoy? ¿Están listos para seguir el ritmo?\nHoy viviremos una aventura llena de movimiento y coordinación en «${t}».`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan los materiales del taller (pañuelos, aros, cintas o instrumentos) a cada niño para que exploren libremente sus movimientos en «${t}».\nLa docente observa y anima al grupo: ¿Hacia dónde puedes mover tu material? ¿Puedes hacerlo arriba, abajo, rápido o lento?\nLuego la docente guía la dinámica corporal y rítmica paso a paso:\na) Exploración del Ritmo y Espacio: Nos desplazamos libremente por todo el salón siguiendo el pulso de la música sin chocarnos.\nb) Secuencia o Juego Guiado: Realizamos los pasos, saltos o giros coordinados de «${t}» en parejas y en ronda.\nc) Vuelta a la Calma y Representación: Nos recostamos o sentamos en círculo respirando suavemente como globos y dibujamos en una hoja lo que más disfrutamos.\nSe celebra lo logrado: ¡Miren qué bien coordinaron sus movimientos y qué bonito compartieron el espacio!\nEn círculo realizamos una última demostración alegre aplaudiendo a cada grupo.`,
      `DESARROLLO: Los niños manipulan y prueban libremente los implementos preparados para «${t}» en un espacio amplio y seguro.\nLa docente fomenta la expresión: ¿Qué movimiento nuevo inventaste? ¿Cómo acompañamos el ritmo con nuestras palmas?\nDesarrollamos la actividad central en tres momentos:\na) Activación corporal: Movemos todo el cuerpo al compás de las claves o pistas musicales.\nb) Reto colectivo: Participamos en las estaciones o coreografía lúdica de «${t}» colaborando con nuestros compañeros.\nc) Relajación y dibujo: Escuchamos una melodía suave para descansar y plasmamos con crayolas nuestra experiencia.\nDestacamos la alegría, coordinación y respeto mostrados por todos.\nCompartimos nuestros dibujos en el mural del salón.`,
      `DESARROLLO: Repartimos los elementos expresivos del taller «${t}» invitando a los niños a crear movimientos espontáneos.\nLa docente acompaña con entusiasmo: ¿Cómo nos movemos si la música sube o baja?\nRealizamos la secuencia motriz y expresiva:\na) Juego individual: Cada niño explora alturas, velocidades y equilibrios con su material.\nb) Dinámica grupal: Formamos rondas, trenes o figuras colectivas desarrollando «${t}».\nc) Calma y verbalización: Respiramos profundo, relajamos el cuerpo y comentamos cómo nos sentimos.\nFelicitamos el entusiasmo y cuidado mutuo durante toda la sesión.\nNos despedimos de la pista con un saludo artístico grupal.`,
      `DESARROLLO: Iniciamos la exploración activa con los materiales preparados para «${t}».\nLa docente pregunta y guía: ¿De qué otra forma podemos pasar o bailar con nuestros amigos?\nAvanzamos por las fases del taller:\na) Desplazamiento libre: Reconocemos el espacio total y parcial moviéndonos con seguridad.\nb) Acción principal: Ejecutamos con alegría los juegos o ritmos de «${t}».\nc) Relajación y registro gráfico: Descansamos sobre petates y dibujamos el momento más divertido.\nRevisamos juntos lo vivido valorando la participación de cada niño y niña.\nGuardamos los implementos en su lugar cantando en equipo.`
    ];
    cierres = [
      `CIERRE: ¿Qué movimiento o paso te gustó más en «${t}»? ¿Cómo se sintió tu cuerpo al jugar y al relajarte? ¿Fue fácil o difícil seguir el ritmo?`,
      `CIERRE: ¿Con qué materiales jugamos hoy en «${t}»? ¿Qué fue lo más divertido de movernos todos juntos? Nos damos un fuerte aplauso.`,
      `CIERRE: ¿Qué partes de nuestro cuerpo movimos en «${t}»? ¿Cómo cuidamos a nuestros compañeros? Ordenamos el espacio con alegría.`,
      `CIERRE: ¿Qué dibujaste sobre tu experiencia en «${t}»? ¿Te gustaría volver a realizar este juego? Felicitamos a todo el grupo.`
    ];
  } else {
    inicios = [
      `INICIO: La docente canta una canción corta motivadora para despertar las manitos creativas y dar inicio al taller «${t}».\nLa docente saca de una caja mágica decorada los materiales, muestras y siluetas grandes preparados para hoy.\nPregunta: ¿Conocen estos materiales? ¿Qué colores, formas y texturas tienen? ¿Qué creen que podemos crear o descubrir hoy en «${t}»?\nHoy vamos a participar en «${t}»: exploraremos los materiales, seguiremos los pasos creativos y compartiremos nuestras obras.`,
      `INICIO: En asamblea entonamos una rima alegre mientras la docente descubre una bandeja sorpresa con los insumos del taller «${t}».\nMostramos una lámina o modelo inspirador y dejamos que los niños observen cada elemento.\nPregunta al grupo: ¿Para qué nos servirán estos materiales? ¿Cómo podemos combinarlos para realizar «${t}» cuidando nuestra aula?\n¡Hoy pondremos en práctica toda nuestra imaginación y talento trabajando en equipo!`,
      `INICIO: Un títere artista llega al salón con una bolsa mágica llena de materiales coloridos para presentar el taller «${t}».\nCantamos juntos una canción corta y observamos las piezas y herramientas que utilizaremos.\nPregunta: ¿Qué les gustaría elaborar hoy en «${t}»? ¿Qué acuerdos de orden y cuidado practicaremos?\n¡Manos listas para tocar, experimentar y crear con alegría!`,
      `INICIO: Nos reunimos en semicírculo y abrimos el 'Cofre de la Creatividad' preparado especialmente para «${t}».\nLa docente muestra los materiales principales e invita a describirlos.\nDialogamos: ¿Qué colores y formas vemos aquí? ¿Alguna vez han realizado algo parecido?\nHoy disfrutaremos paso a paso de nuestro taller «${t}».`
    ];
    desarrollos = [
      `DESARROLLO: Se entregan los materiales del taller a cada niño o grupo pequeño para desarrollar «${t}». ¡Exploren libremente los materiales! Tóquenlos, observen sus formas, colores y texturas.\nLa docente observa y fomenta la verbalización: ¿Qué material estás usando? ¿Cómo lo vas a combinar o colocar?\nLa docente orienta la actividad práctica paso a paso:\na) Exploración y Selección: Cada niño elige y organiza en su mesa los elementos e insumos principales para «${t}».\nb) Elaboración y Acción Creativa: Desarrollan paso a paso «${t}» experimentando, armando, pintando o clasificando con autonomía y apoyo afectuoso de la docente.\nc) Detalles y Socialización en el Entorno: Completan los detalles finales de su trabajo, lo relacionan con su entorno de aula y dejan ordenado su espacio.\nSe revisa lo que se logró: ¡Miren qué bien lo hicieron y qué creativos quedaron todos los trabajos de hoy!\nCon las producciones terminadas, la docente y los niños arman una exposición o mural colectivo de «${t}» en la pizarra, nombrando lo que cada uno realizó.`,
      `DESARROLLO: Cada mesa recibe sus bandejas con insumos variados para experimentar libremente en «${t}».\nLa docente acompaña con preguntas: ¿Qué colores o piezas elegiste? ¿Qué forma le estás dando a tu creación?\nRealizamos la secuencia guiada del taller:\na) Primer paso - Reconocimiento: Identificamos las características de cada material preparado para «${t}».\nb) Segundo paso - Manos a la obra: Aplicamos la técnica o dinámica del taller combinando formas, colores y texturas con creatividad.\nc) Tercer paso - Presentación grupal: Ubicamos nuestras creaciones en el panel del salón y compartimos cómo las hicimos.\nCelebramos juntos el esfuerzo y cuidado de los materiales en cada mesa.\nRecorremos nuestra pequeña galería felicitando el trabajo de todos nuestros amigos.`,
      `DESARROLLO: Se distribuyen los recursos en cada equipo invitando a manipularlos con curiosidad durante «${t}».\nLa docente motiva la expresión oral: ¿Qué estás construyendo o decorando? ¿Por qué elegiste esos elementos?\nAvanzamos por las tres etapas de la actividad:\na) Organización de materiales: Clasificamos y preparamos las piezas o pinturas que vamos a emplear.\nb) Desarrollo creativo: Elaboramos con entusiasmo «${t}», ayudándonos solidariamente entre compañeros.\nc) Asociación y exhibición: Relacionamos lo creado con objetos o vivencias del aula y lo exponemos en la pizarra.\nRevisamos con alegría todo lo logrado por el grupo.\nNos brindamos un aplauso por mantener el salón limpio y ordenado.`,
      `DESARROLLO: Los niños reciben sus materiales individuales y grupales para dar vida al taller «${t}».\nLa docente observa y conversa: ¿Qué paso estás realizando ahora? ¿Cómo te está quedando?\nDesarrollamos la experiencia en tres momentos:\na) Contacto inicial: Exploramos texturas, tamaños y posibilidades de los materiales entregados.\nb) Creación paso a paso: Construimos, modelamos o pintamos nuestra propuesta de «${t}» al compás de música suave.\nc) Mural colectivo: Integramos todos los trabajos en un rincón especial del aula nombrando cada elemento utilizado.\nVerificamos juntos qué hermoso quedó nuestro mural del día.\nGuardamos los materiales restantes cantando la canción del orden.`
    ];
    cierres = [
      `CIERRE: ¿Qué fue lo que más te gustó de «${t}»? ¿Qué materiales utilizaste para tu creación? ¿Fue fácil o difícil realizarlo hoy?`,
      `CIERRE: ¿Cómo te sentiste participando en el taller «${t}»? ¿Qué construiste o creaste con tus amigos? ¿A quién se lo mostrarás?`,
      `CIERRE: ¿Qué pasos seguimos hoy en «${t}»? ¿Cuál fue tu parte favorita del taller? Ordenamos el aula y nos felicitamos.`,
      `CIERRE: ¿Qué aprendimos y creamos hoy en «${t}»? ¿Te gustó compartir los materiales con tu equipo? Nos damos un fuerte aplauso.`
    ];
  }

  const ini = inicios[v];
  const des = desarrollos[v];
  const cie = cierres[v];
  return {
    inicio: ini,
    desarrollo: des,
    cierre: cie,
    bloque: `Taller: ${t}\n${ini}\n${des}\n${cie}`,
  };
}

function generateSessionEdge({
  titulo,
  fecha = "",
  taller = "",
  edad = "4 años",
  nombre_proyecto = "",
  competencia_id = null,
  variant = 0,
}) {
  const tClean = String(titulo || "Sesión de Aprendizaje").trim();
  const tTaller = String(taller || "").trim();
  const tEdad = String(edad || "4 años").trim();
  const tProy = String(nombre_proyecto || "").trim();
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;

  const chosenComp = getCompetenciaById(competencia_id) || inferCompetencia(tClean, tTaller);
  const compId = String(chosenComp.id);
  const tplList = COMP_TEMPLATES[compId] || COMP_TEMPLATES["com_oral"];
  const tpl = tplList[v] || tplList[0];

  const repl = (str) => {
    let s = String(str || "").replaceAll("__TITULO__", tClean).replaceAll("__EDAD__", tEdad);
    if (tProy) {
      s = s.replaceAll("__PROYECTO__", tProy);
    } else {
      s = s.replaceAll(" en el marco del proyecto «__PROYECTO__»", "").replaceAll("__PROYECTO__", "");
    }
    return s;
  };

  const prop = repl(tpl.prop);
  const des = repl(tpl.des);
  const critList = (tpl.crit || []).map(repl);
  const evid = repl(tpl.evid);
  const preg = repl(tpl.preg || `¿Qué queremos descubrir y compartir hoy en «${tClean}»?`);
  const strictAct = repl(tpl.act || "");
  const recList = (tpl.rec || []).map(repl);

  const ctxMoments = contextualMomentsForTitle(tClean, tProy, compId, v);
  const cieEnriquecido = `Socialización y metacognición: ${ctxMoments.cie} Valoramos las evidencias de los niños y brindamos retroalimentación positiva.`;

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
    `TÍTULO: ${tClean.toUpperCase()}`,
    "",
    "INICIO:",
    `Motivación:\n${ctxMoments.mot}`,
    `Saberes previos:\n${ctxMoments.sab}`,
    `Pregunta retadora:\n${preg}`,
    `Propósito de la sesión:\nLa docente comunica con entusiasmo: «Hoy trabajaremos '${tClean}'. ${prop}»`,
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
  if (tTaller) {
    const ctxT = contextualTallerForTitle(tTaller, tEdad, v);
    tallerBloque = ctxT.bloque;
    partesSecuencia.push("", `Taller: ${tTaller}`, ctxT.inicio, ctxT.desarrollo, ctxT.cierre);
    recList.push(`Materiales específicos para el taller «${tTaller}»`);
  }

  partesSecuencia.push("", "ACTIVIDADES DE SALIDA");

  return {
    fecha: String(fecha || "").trim(),
    titulo: tClean,
    taller: tTaller,
    taller_detalle: tallerBloque,
    competencia_id: compId,
    area: String(chosenComp.area),
    competencia: String(chosenComp.competencia),
    estandar: String(chosenComp.estandar),
    capacidades: (chosenComp.capacidades || []).map((c) => `• ${c}`).join("\n"),
    procesos_didacticos: (chosenComp.procesos_didacticos || []).map((p) => p.paso).filter(Boolean),
    proposito: prop,
    desempeno: des,
    criterio_evaluacion: critList.map((c) => `• ${c}`).join("\n"),
    evidencias: evid,
    secuencia_didactica: partesSecuencia.join("\n"),
    recursos: recList.map((r) => `• ${r}`).join("\n"),
    variant: v,
  };
}

function generateSituacionEdge({
  nombre_proyecto = "",
  edad = "4 años",
  titulos = [],
  variant = 0,
}) {
  const proy = String(nombre_proyecto || "NUESTRO PROYECTO DE APRENDIZAJE").trim();
  const muestra = (titulos || [])
    .map((t) => String(t || "").trim())
    .filter(Boolean)
    .slice(0, 6)
    .join(", ");
  const actRef = muestra || "juegos cooperativos, cuentos, canciones, indagaciones y talleres artísticos";
  const v = Math.abs(parseInt(variant || 0, 10)) % 4;

  const variants = [
    `En el aula de ${edad}, durante las actividades cotidianas y el juego libre en sectores, los niños y las niñas muestran gran curiosidad, entusiasmo e interés por participar en experiencias vinculadas a «${proy}» (${actRef}), compartiendo espontáneamente sus ideas, escuchando a sus compañeros y fortaleciendo los lazos de amistad y sana convivencia.\n\nFrente a este interés del grupo, nos planteamos los siguientes retos pedagógicos: ¿Qué sabemos acerca de «${proy}» y qué nos gustaría descubrir? ¿Cómo podemos organizarnos para participar todos respetando nuestras cualidades y diferencias? ¿Qué actividades creativas realizaremos juntos para aprender y celebrar?\n\nA partir de estas preguntas retadoras, los niños y las niñas protagonizarán experiencias lúdicas, comunicativas, artísticas, motrices y matemáticas que potenciarán su expresión oral, comprensión de textos, autonomía, empatía y resolución de problemas con material concreto.`,
    `Los niños y las niñas de ${edad} dialogan con alegría durante la asamblea matutina sobre sus vivencias familiares y del jardín, surgiendo su motivación por explorar el proyecto «${proy}». Se observa que disfrutan trabajar en equipo, hacer preguntas curiosas y expresarse a través del juego, el arte y el movimiento en actividades como: ${actRef}.\n\nAnte esta situación significativa, proponemos las siguientes preguntas movilizadoras: ¿Cómo podemos planificar juntos nuestro proyecto «${proy}»? ¿De qué manera podemos expresar nuestras emociones, talentos e ideas para que todos se sientan valorados e incluidos? ¿Cómo compartiremos con la comunidad educativa lo aprendido?\n\nDurante el desarrollo de la experiencia, movilizarán competencias de Comunicación, Personal Social, Matemática, Psicomotricidad y Ciencia y Tecnología en un clima afectivo, inclusivo y lleno de disfrute.`,
    `En nuestra aula de ${edad}, se ha identificado la oportunidad de fortalecer la expresión oral, el trabajo colaborativo, el pensamiento matemático y la creatividad partiendo de los intereses genuinos de los niños y las niñas en torno a «${proy}». Durante los momentos de recreo y asamblea, comentan con entusiasmo sobre ${actRef}, deseando ser protagonistas de sus propios descubrimientos.\n\nPor ello, asumimos como grupo los siguientes desafíos: ¿Qué actividades divertidas podemos realizar en «${proy}»? ¿Qué acuerdos de buen trato necesitamos practicar para jugar, investigar y crear en armonía? ¿Cómo presentaremos nuestras producciones y cuentos creados en clase?\n\nEsta experiencia de aprendizaje integrará el enfoque de derechos, inclusión y orientación al bien común del CNEB (MINEDU), garantizando aprendizajes vivenciales mediante el juego simbólico y la manipulación de materiales concretos.`,
    `Durante las primeras conversaciones de la semana en el aula de ${edad}, los niños y las niñas manifestaron gran emoción e iniciativa frente a la temática «${proy}», planteando ideas creativas para desarrollar experiencias como ${actRef}. Asimismo, se evidencia la importancia de seguir afianzando la escucha activa, la autonomía, el conteo vivencial y la producción de textos a su manera.\n\nEn este contexto, planteamos los retos que guiarán nuestra aventura pedagógica: ¿Qué queremos lograr con nuestro proyecto «${proy}»? ¿Cómo resolveremos juntos los juegos matemáticos, lecturas de imágenes y talleres del aula? ¿Qué mensaje construiremos para nuestras familias y compañeros?\n\nA través de sesiones dinámicas y atención a la diversidad (DUA), cada niño y niña construirá aprendizajes significativos desarrollando seguridad, identidad, expresión artística y habilidades comunicativas.`
  ];
  return variants[v];
}

window.EDUCA_ENGINE={COMPETENCIAS_INICIAL,COMPETENCIAS_SUMMARY,DEFAULT_TEMPLATE_PARSED,COMP_TEMPLATES,normText,getCompetenciaById,inferCompetencia,contextualMomentsForTitle,contextualTallerForTitle,generateSessionEdge,generateSituacionEdge};
})();
