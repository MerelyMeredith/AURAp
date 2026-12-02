## ============================================================================
## AURA+ | BLOQUE 3 - S3: AUTOACEPTACIÓN Y EL REFLEJO EN EL ESPEJO
## ============================================================================
## Basado en el documento de especificaciones técnicas:
## references/sprint2/SCRIP S1-S6.txt (Líneas 263-376)
##
## Este bloque cubre:
## 1. Bienvenida institucional de Geo a la Sesión 3.
## 2. Escala interactiva inicial de estado de ánimo (1 al 10).
## 3. Pausa activa de Relajación Progresiva en el jardín.
## 4. Registro y reflexión del hábito: Línea de Tiempo y Detector de Optimismo.
## 5. Dinámica central 1: "El reflejo en el espejo" (virtudes personales).
## 6. Dinámica central 2: "El cofre de cosas chidas sobre mí" (virtudes y 3 halagos).
## 7. Reflexiones comunitarias del grupo ("No estás solo/a": Camila, Mateo, Sofía).
## 8. Lista de comprobación semanal en la Guía Digital.
## 9. Escalas de evaluación final y exportación de telemetría clínica.
## ============================================================================

init offset = -1

# Variables de estado para el Bloque 3
default s3_espejo_mensaje = ""
default s3_virtudes_elegidas = []
default s3_halago_1 = ""
default s3_halago_2 = ""
default s3_halago_3 = ""

label iniciar_bloque_3_s3:
    # Vinculamos la sesión al motor de telemetría como Sesión 3
    python:
        if active_patient:
            telemetria.start_session(active_patient, session_number=3)

    # Mostramos el botón de retroceso HUD accesible
    show screen hud_boton_atras

    # -------------------------------------------------------------------------
    # 1. BIENVENIDA INSTITUCIONAL POR GEO
    # -------------------------------------------------------------------------
    scene bg entrada_escuela with fade
    narrator "AURA+ sube de nivel, cuida tu mente."

    scene bg aula_clases with dissolve

    show geo sonriendo at grid_pos_center, anime_pop_in
    show anime_sparkles:
        pos (620, 220)
    geo "¡Hola de nuevo, [active_patient.name]! Te damos la bienvenida a la Sesión 3 del programa digital de acompañamiento AURA plus (+)."
    geo "Hoy daremos un paso muy especial enfocado en la autoaceptación, reconociendo tus virtudes, talentos y aprendiendo a valorar lo grandios[p_o] que eres."

    show geo explicativo
    geo "Antes de explorar tus fortalezas, conectaremos con nuestro cuerpo y liberaremos tensiones a través de nuestra pausa de Relajación Progresiva."

    # -------------------------------------------------------------------------
    # 2. ESCALA INTERACTIVA INICIAL (1 AL 10)
    # -------------------------------------------------------------------------
    call screen escala_evaluacion_simple(pregunta="¿Cómo te sientes antes de iniciar la sesión?")

    # -------------------------------------------------------------------------
    # 3. PAUSA DE RELAJACIÓN PROGRESIVA EN EL JARDÍN
    # -------------------------------------------------------------------------
    scene bg jardin_relajacion with fade

    # TODO: [Minijuego Dedicado: Silueta Interactiva de Zonas Musculares con retroalimentación cromática]
    show geo alentador at grid_pos_center, anime_pop_in
    geo "Ubícate en una posición cómoda. Cierra suavemente los ojos y concéntrate en tu respiración..."

    show geo explicativo
    geo "• Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... siente la tensión... ahora relaja."

    geo "• Brazos: Lleva los codos hacia atrás haciendo fuerza... tensiona, tensiona... ahora relaja."

    geo "• Cabeza y Cuello: Lleva la cabeza hacia atrás mientras levantas las cejas... tensiona... ahora relaja."

    geo "• Ojos y Nariz: Aprieta tus párpados y arruga la nariz haciendo una mueca... tensiona... ahora relaja."

    geo "• Boca y Mandíbula: Aprieta los dientes, labios y la lengua contra el paladar... tensiona... ahora relaja."

    geo "• Hombros y Pecho: Echa los hombros hacia atrás intentando juntar los omóplatos... tensiona... ahora relaja."

    geo "• Estómago y Piernas: Encoge el estómago y aprieta tus muslos... tensiona... ahora relaja."

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "Disfruta de esta sensación de tranquilidad. Respira hondo y abre lentamente los ojos."

    # -------------------------------------------------------------------------
    # 4. REVISIÓN DE HÁBITOS DE LA SEMANA
    # -------------------------------------------------------------------------
    scene bg aula_clases with dissolve

    show geo sonriendo at grid_pos_center, anime_pop_in
    geo "Durante esta semana practicaste la Línea de Tiempo Positiva y tu Detector de Optimismo diario."
    geo "¿Cómo te fue al realizar tus tareas en casa?"

    $ telemetria.iniciar_cronometro()

    menu:
        "Pude registrar mis momentos positivos diariamente con facilidad.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S3: Registro diario fluido",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            show anime_sparkles:
                pos (620, 220)
            geo "¡Qué excelente constancia estás logrando! Entrenar a tu mente para identificar lo bueno de cada día de forma natural es una de las mejores herramientas para construir bienestar."
            geo "Reconocer esos pequeños detalles te demuestra que siempre hay motivos para sonreír. ¡Sigue así!"

        "Me costó trabajo recordar escribir mis momentos positivos, pero lo intenté.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S3: Esfuerzo con paciencia",
                asertividad=+1,
                amabilidad=0,
                is_risk=False
            )
            show geo alentador at anime_pop_in
            geo "¡Tu esfuerzo vale muchísimo! Crear un hábito nuevo requiere tiempo y práctica, por lo que es completamente normal que a veces se nos pase."
            geo "Lo verdaderamente importante es que mantuviste la intención y lo intentaste con paciencia. ¡Cada día es una nueva oportunidad!"

        "Me sirvió mucho para cambiar mi estado de ánimo durante el día.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S3: Transformación activa del estado de ánimo",
                asertividad=+2,
                amabilidad=+2,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            geo "¡Ese es el poder del enfoque positivo! Comprobar que puedes transformar tu estado de ánimo al recordar o anotar un momento agradable te demuestra el gran control que tienes sobre tus emociones."
            geo "¡Tienes una herramienta maravillosa en tus manos!"

    show geo explicativo
    geo "Recuerda que entrenar la mente para reconocer lo bueno es un hábito que se fortalece día a día."

    # -------------------------------------------------------------------------
    # 5. ACTIVIDAD CENTRAL 1: EL REFLEJO EN EL ESPEJO
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "La autoaceptación es la capacidad de valorar tus características con satisfacción y tranquilidad."
    geo "Imagina por un momento que estás frente a un espejo especial que solo refleja los aspectos positivos de ti como persona."

    # TODO: [Minijuego Dedicado: Espejo Luminoso con Destellos de Virtudes]
    show geo alentador
    geo "¿Qué crees que diría ese espejo sobre ti si tuviera la oportunidad de hablarte?"

    $ s3_espejo_mensaje = renpy.input("Escribe lo que el espejo positivo diría sobre tus virtudes y talentos:", default="Que tengo un gran corazón, que soy perseverante y que tengo mucho valor por delante", length=120)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Hermosas palabras! Todo lo que escribiste refleja tu valor real como persona."

    # -------------------------------------------------------------------------
    # 6. ACTIVIDAD CENTRAL 2: EL COFRE DE COSAS CHIDAS SOBRE MÍ
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Nadie conoce tan bien como tú tus habilidades, valores y talentos."
    geo "En esta actividad vamos a guardar tus fortalezas en tu cofre de cosas chidas sobre ti."

    # TODO: [Minijuego Dedicado: Cofre Digital de Virtudes y Halagos con Animación de Destellos]
    show geo alentador
    geo "Paso 1: ¿Cuáles de estas virtudes reconoces principalmente en ti?"

    $ telemetria.iniciar_cronometro()
    menu:
        "Amabilidad, empatía y buen corazón":
            $ s3_virtudes_elegidas = ["Amabilidad", "Empatía", "Buen Corazón"]
            $ telemetria.registrar_decision("Virtudes S3: Relacionales", +2, +2, False)

        "Constancia, superación y valentía":
            $ s3_virtudes_elegidas = ["Constancia", "Superación", "Valentía"]
            $ telemetria.registrar_decision("Virtudes S3: Resiliencia", +2, +1, False)

        "Creatividad, curiosidad y sentido del humor":
            $ s3_virtudes_elegidas = ["Creatividad", "Curiosidad", "Sentido del Humor"]
            $ telemetria.registrar_decision("Virtudes S3: Expresivas", +2, +1, False)

        "Honestidad, respeto y gratitud":
            $ s3_virtudes_elegidas = ["Honestidad", "Respeto", "Gratitud"]
            $ telemetria.registrar_decision("Virtudes S3: Éticas", +2, +2, False)

    show geo sonriendo at anime_hop
    geo "Paso 2: Con base en tus cualidades, escribe tres frases para halagarte a ti mism[p_o] como si te las dijera alguien que te aprecia mucho."

    $ s3_halago_1 = renpy.input("Halago 1 (ej. 'Eres una persona perseverante que encuentra siempre la forma de salir adelante'):", default="Soy una persona noble y resiliente con capacidad de aprender", length=90)
    $ s3_halago_2 = renpy.input("Halago 2:", default="Merezco valorarme y tener paciencia con mi proceso", length=90)
    $ s3_halago_3 = renpy.input("Halago 3:", default="Tengo talentos únicos que iluminan a quienes me rodean", length=90)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Tus halagos han quedado protegidos en tu cofre! Podrás acudir a ellos siempre que necesites recordar tus fortalezas."

    # -------------------------------------------------------------------------
    # 7. REFLEXIONES COMUNITARIAS ("NO ESTÁS SOLO/A")
    # -------------------------------------------------------------------------
    show geo explicativo at grid_pos_center, anime_pop_in
    geo "Socializar y leer las vivencias de la comunidad nos ayuda a comprender que todos tenemos virtudes únicas y compartimos inquietudes similares."
    geo "Escuchemos lo que compartieron tus compañeros:"

    geo "• Camila: 'Al principio me daba un poco de pena halagarme a mí misma, pero al escribirlo sentí paz y me di cuenta de que valgo mucho.'"
    geo "• Mateo: 'Descubrí que a veces soy muy duro conmigo mismo. Ver mi reflejo positivo me ayudó a recordar mis virtudes.'"
    geo "• Sofía: 'Guardar mis halagos en el cofre me hace sentir más segura para enfrentar días difíciles.'"

    $ telemetria.iniciar_cronometro()
    menu:
        "¿Qué aprendizaje o perspectiva positiva te llevas al conocer las vivencias de tus compañeros?":
            pass

        "Que tratarse con amabilidad y autocompasión es necesario para estar bien.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Comunidad S3: Autocompasión",
                asertividad=+2,
                amabilidad=+2,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            geo "¡Exactamente! Ser nuestro propio aliado es el fundamento de la autoaceptación."

        "Que no hay nada de malo en reconocer lo bueno que tenemos dentro.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Comunidad S3: Orgullo sano",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "Totalmente. Reconocer nuestras fortalezas no es vanidad; es justicia con nosotros mismos."

    # -------------------------------------------------------------------------
    # 8. LISTA DE COMPROBACIÓN SEMANAL
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Para mantener activos estos aprendizajes durante la semana, realizaremos tres actividades en tu Guía Digital:"
    geo "1. Lectura de cosas chidas sobre ti: Leer en voz alta al menos uno de tus halagos del cofre cada día."
    geo "2. Pausa de Relajación: Practicar la relajación progresiva para liberar tensiones fisiológicas."
    geo "3. Registro de Ánimo: Anotar tu estado de ánimo diario en la Guía Digital."

    # -------------------------------------------------------------------------
    # 9. ESCALAS DE EVALUACIÓN FINAL Y EXPORTACIÓN CLÍNICA
    # -------------------------------------------------------------------------
    show geo alentador at anime_hop
    geo "¡Felicitaciones por completar la Sesión 3! Antes de despedirnos, responde brevemente a estas preguntas en tu pantalla:"

    # Se despliega el screen de 4 escalas (1 al 10)
    call screen escala_evaluacion_final

    show geo sonriendo at grid_pos_center, anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 4 para seguir cuidando tu mente."

    # Exportación automática del reporte psicométrico de la Sesión 3
    $ export_path = exportar_telemetria()

    if export_path:
        narrator "El informe clínico de la Sesión 3 ha sido exportado exitosamente a Excel: [telemetria_ultimo_archivo_generado]"

    hide screen hud_boton_atras

    # Pantalla de cierre con +1000 de AURA
    call screen pantalla_cierre_bloque(1000, "AURA+ sube de nivel, cuida tu mente.")

    # Retorno al selector de bloques
    jump selector_bloques
