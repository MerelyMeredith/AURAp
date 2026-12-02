## ============================================================================
## AURA+ | BLOQUE 6 - S6: CONTROL EMOCIONAL (MIS GUSTOS AL RESCATE Y GOCE)
## ============================================================================
## Basado en el documento de especificaciones técnicas:
## references/sprint2/SCRIP S1-S6.txt (Líneas 715-922)
##
## Este bloque cubre:
## 1. Bienvenida institucional de Geo a la Sesión 6.
## 2. Escala interactiva inicial de estado de ánimo (1 al 10).
## 3. Pausa activa de Entrenamiento Autógeno en el jardín (calor reparador).
## 4. Registro y reflexión del hábito: Seguimiento de acciones del Giro de 180°.
## 5. Dinámica central 1: "Mis gustos al rescate" (Kit de Recarga Emocional).
## 6. Dinámica central 2: "¿Por qué estaba feliz la última vez?" (Evocación).
## 7. Reflexiones comunitarias del grupo ("No estás solo/a": Camila, Mateo, Sofía).
## 8. Lista de comprobación semanal en la Guía Digital.
## 9. Escalas de evaluación final y exportación de telemetría clínica.
## ============================================================================

init offset = -1

# Variables de estado para el Bloque 6
default s6_kit_actividades = []
default s6_recuerdo_fecha = ""
default s6_recuerdo_evento = ""
default s6_recuerdo_sensaciones = ""

label iniciar_bloque_6_s6:
    # Vinculamos la sesión al motor de telemetría como Sesión 6
    python:
        if active_patient:
            telemetria.start_session(active_patient, session_number=6)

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
    geo "¡Hola de nuevo, [active_patient.name]! Te damos la bienvenida a la Sesión 6 de AURA plus (+)."
    geo "Hoy iniciaremos el eje de Control Emocional, aprendiendo a conectar con la capacidad de disfrutar y valorar los momentos felices."

    show geo explicativo
    geo "Para iniciar con mente abierta, realizaremos una técnica especial para liberar la tensión del cuerpo y registraremos tu estado de ánimo inicial."

    # -------------------------------------------------------------------------
    # 2. ESCALA INTERACTIVA INICIAL (1 AL 10)
    # -------------------------------------------------------------------------
    call screen escala_evaluacion_simple(pregunta="¿Cómo te sientes antes de iniciar la sesión?")

    # -------------------------------------------------------------------------
    # 3. ENTRENAMIENTO AUTÓGENO EN EL JARDÍN
    # -------------------------------------------------------------------------
    scene bg jardin_relajacion with fade

    # TODO: [Minijuego Dedicado: Silueta Corporal Interactiva con Onda Dorada Ascendente y Pulso de Respiración]
    show geo alentador at grid_pos_center, anime_pop_in
    geo "Bienvenid[p_o] a esta pausa de relajación. Hoy realizaremos el Entrenamiento Autógeno, una técnica especial para liberar la tensión a través de la concentración y el calor reparador."

    show geo explicativo
    geo "Busca una postura completamente cómoda, ya sea recostad[p_o] o reclinad[p_o] en tu asiento. Cierra suavemente los ojos o mantén la mirada fija en la pantalla."

    geo "Comienza realizando tres respiraciones profundas por la nariz... Inhala despacio... y exhala liberando todo el aire..."

    show geo alentador at anime_hop
    geo "Ahora, en tu mente, repite en silencio junto conmigo:\n'Estoy completamente tranquil[p_o]... Estoy completamente tranquil[p_o]...'"

    geo "En la medida en que respiras lenta y profundamente, empezarás a sentir que la temperatura de tus pies aumenta... Es una sensación agradable que se traslada poco a poco a tus piernas... y a tu tronco."

    geo "Siente cómo tus manos se calientan, al igual que tus brazos... tu cuello... y lentamente cubre tu rostro y tu cabeza."

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "Ahora que tu cuerpo se siente aliviado y relajado, imagínate como un ser en calma, tranquil[p_o] y satisfech[p_o] con tu vida."

    geo "Vendrán a tu recuerdo imágenes tuyas realizando actividades que te agradan... compartiendo con personas que son importantes para ti... sintiéndote apoyad[p_o] y reconocid[p_o]..."

    geo "Visualízate cumpliendo las metas que te has trazado, reconociendo fácilmente tus virtudes y disfrutando de tu vida... Sintiéndote feliz y plen[p_o]."

    geo "Experimenta esta sensación de bienestar que se queda contigo, de tal forma que, al salir de este estado, continuarás experimentando tranquilidad."

    show geo explicativo
    geo "Ahora vas a empezar a hacerte consciente nuevamente de tu cuerpo. Siente cómo la temperatura de cada parte vuelve a su estado natural... Siente la tibieza en tus pies, piernas, tronco, brazos y rostro."

    show geo sonriendo at anime_hop
    geo "A la cuenta de tres, abrirás lentamente tus ojos, recordando la sensación de bienestar que se ha quedado contigo:\nUno... (respiración profunda)\nDos... (movimiento suave de manos)\nTres... (abrir los ojos con serenidad)."

    # -------------------------------------------------------------------------
    # 4. REVISIÓN DE HÁBITOS DE LA SEMANA
    # -------------------------------------------------------------------------
    scene bg aula_clases with dissolve

    show geo sonriendo at grid_pos_center, anime_pop_in
    geo "En la sesión anterior iniciaste tu Giro de 180 grados."
    geo "¿Cómo te fue poniendo en práctica tus acciones de cambio durante la semana?"

    $ telemetria.iniciar_cronometro()

    menu:
        "Logré realizar mis acciones de cambio y me sentí con mayor bienestar.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S6: Éxito en acciones de cambio con bienestar",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            show anime_sparkles:
                pos (620, 220)
            geo "¡Qué gran alegría! Experimentar este bienestar es la prueba de que tienes el poder de transformar tus hábitos."
            geo "Reconocer que tus propias decisiones generan un cambio positivo en cómo te sientes refuerza tu fortaleza interior. ¡Sigue adelante con esa misma determinación!"

        "Intenté cambiar mis respuestas impulsivas y noté mejoras en mis relaciones.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S6: Mejora de relaciones por autocontrol",
                asertividad=+2,
                amabilidad=+2,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "¡Un avance enorme! Pausar e intentar responder con serenidad en lugar de reaccionar demuestra una gran madurez emocional."
            geo "Notar cómo mejora la convivencia con las personas que te rodean te confirma que el esfuerzo vale totalmente la pena."

        "Me costó trabajo mantener el hábito, pero continuaré practicándolo.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S6: Dificultad pero persistencia paciente",
                asertividad=+1,
                amabilidad=0,
                is_risk=False
            )
            show geo alentador at anime_pop_in
            geo "¡Esa actitud de perseverancia es valiosísima! Cambiar un hábito lleva tiempo y es completamente normal tener días difíciles."
            geo "Lo importante es que no te rindes y sigues intentándolo con paciencia y autocompasión. Cada nuevo intento suma a tu crecimiento."

    show geo sonriendo at anime_hop
    geo "Recuerda que la transformación personal no ocurre de la noche a la mañana: se construye paso a paso con cada pequeña decisión que tomas a tu favor."

    # -------------------------------------------------------------------------
    # 5. ACTIVIDAD CENTRAL 1: MIS GUSTOS AL RESCATE
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "El autocuidado implica dedicar tiempo a las actividades que nos apasionan."
    geo "En la actividad 'Mis gustos al rescate', armaremos tu Kit de Recarga Emocional seleccionando tus actividades preferidas de disfrute."

    # TODO: [Minijuego Dedicado: Botiquín Kit de Recarga Emocional con Tarjetas Interactivas]
    show geo alentador
    geo "¿Qué grupo de actividades disfrutas más para recargar tu energía?"

    $ telemetria.iniciar_cronometro()
    menu:
        "Actividades creativas y artísticas (dibujar, música, escribir o fotos)":
            $ s6_kit_actividades = ["Dibujar o bocetear", "Escuchar mi música favorita", "Escribir o hacer journaling"]
            $ telemetria.registrar_decision("Kit Emocional S6: Creativo", +2, +1, False)

        "Movimiento físico y deportes (fútbol, bicicleta, patinar o bailar)":
            $ s6_kit_actividades = ["Practicar deporte", "Salir a caminar o bicicleta", "Bailar en mi habitación"]
            $ telemetria.registrar_decision("Kit Emocional S6: Deportivo", +2, +1, False)

        "Entretenimiento y descanso (videojuegos, ver películas, leer manga)":
            $ s6_kit_actividades = ["Jugar mi videojuego favorito", "Ver una película o serie", "Leer un libro o cómic"]
            $ telemetria.registrar_decision("Kit Emocional S6: Entretenimiento", +2, +1, False)

        "Conexión con otros y naturaleza (mascotas, salir con amigos o cocinar)":
            $ s6_kit_actividades = ["Acariciar o jugar con mi mascota", "Platicar y reír con amigos", "Cuidar plantas o naturaleza"]
            $ telemetria.registrar_decision("Kit Emocional S6: Social y Naturaleza", +2, +2, False)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Tu Kit de Recarga Emocional ha quedado guardado!\n• [s6_kit_actividades[0]]\n• [s6_kit_actividades[1]]\n• [s6_kit_actividades[2]]"

    # -------------------------------------------------------------------------
    # 6. ACTIVIDAD CENTRAL 2: ¿POR QUÉ ESTABA FELIZ LA ÚLTIMA VEZ?
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Recordar momentos de alegría revive emociones positivas en el presente."
    geo "En la actividad '¿Por qué estaba feliz la última vez?' conectarás con un recuerdo grato reciente."

    # TODO: [Minijuego Dedicado: Tarjeta Interactiva de Evocación de Momentos Felices]
    show geo alentador
    geo "Cuéntame brevemente sobre ese momento especial:"

    $ s6_recuerdo_fecha = renpy.input("¿Cuándo fue la última vez que te sentiste muy feliz? (ej. el fin de semana pasado, un cumpleaños):", default="El fin de semana pasado", length=60)
    $ s6_recuerdo_evento = renpy.input("¿Qué evento o situación ocurrió en ese momento?:", default="Compartir una tarde de risas y anécdotas con personas queridas", length=90)
    $ s6_recuerdo_sensaciones = renpy.input("¿Qué emociones y sensaciones sentiste en tu cuerpo?:", default="Paz en el pecho, alegría sincera y mucha ligereza", length=90)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Hermoso recuerdo! Revivir la felicidad te demuestra que tienes la capacidad de generar y disfrutar momentos agradables."

    # -------------------------------------------------------------------------
    # 7. REFLEXIONES COMUNITARIAS ("NO ESTÁS SOLO/A")
    # -------------------------------------------------------------------------
    show geo explicativo at grid_pos_center, anime_pop_in
    geo "Socializar lo que nos hace felices nos recuerda que la alegría es contagiosa y compartida."
    geo "Veamos lo que compartieron tus compañeros:"

    geo "• Camila: 'Recordar la tarde que fui al parque con mis primos me hizo sonreír y darme cuenta de que tengo momentos muy bonitos.'"
    geo "• Mateo: 'Escribir mis gustos me recordó que llevaba semanas sin tocar la guitarra; voy a retomarla este fin de semana.'"
    geo "• Sofía: 'Recordar la noche de películas que pasé con mi hermana me hizo ver que los momentos más sencillos son los que me dan más tranquilidad.'"

    $ telemetria.iniciar_cronometro()
    menu:
        "¿Qué actividad de goce te gustaría retomar durante esta semana?":
            pass

        "Una actividad creativa o deportiva para despejar mi mente.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Goce S6: Actividad creativa/deportiva",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            geo "¡Excelente! Darle espacio a tu talento y energía física te renovará por completo."

        "Un momento sencillo con personas significativas o con mi mascota.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Goce S6: Vínculo afectivo sencillo",
                asertividad=+2,
                amabilidad=+2,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "Completamente de acuerdo. Los vínculos afectivos genuinos son el mejor refugio emocional."

    # -------------------------------------------------------------------------
    # 8. LISTA DE COMPROBACIÓN SEMANAL
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Tu tarea esta semana en la Guía Digital será seleccionar una actividad de tu lista de gustos, realizarla y describir tu experiencia:"
    geo "1. Actividad de disfrute: Seleccionar y llevar a cabo al menos una actividad de tu kit que disfrutes."
    geo "2. Registro de Experiencia: Escribir en tu Guía Digital cómo te sentiste al realizarla."
    geo "3. Pausa de relajación: Practicar tu rutina de relajación o entrenamiento autógeno."

    # -------------------------------------------------------------------------
    # 9. ESCALAS DE EVALUACIÓN FINAL Y EXPORTACIÓN CLÍNICA
    # -------------------------------------------------------------------------
    show geo alentador at anime_hop
    geo "¡Felicitaciones por completar la Sesión 6! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"

    call screen escala_evaluacion_final

    show geo sonriendo at grid_pos_center, anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Felicitaciones por completar la Sesión 6! Tus registros han quedado guardados."
    geo "Nos vemos en la Sesión 7 para aprender estrategias de afrontamiento y resolución de problemas."

    # Exportación automática del reporte psicométrico de la Sesión 6
    $ export_path = exportar_telemetria()

    if export_path:
        narrator "El informe clínico de la Sesión 6 ha sido exportado exitosamente a Excel: [telemetria_ultimo_archivo_generado]"

    hide screen hud_boton_atras

    # Pantalla de cierre con +1000 de AURA
    call screen pantalla_cierre_bloque(1000, "AURA+ sube de nivel, cuida tu mente.")

    # Retorno al selector de bloques
    jump selector_bloques
