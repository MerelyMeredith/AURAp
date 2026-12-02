## ============================================================================
## AURA+ | BLOQUE 4 - S4: MI PRIORIDAD HOY (CUMPLIMIENTO DE METAS)
## ============================================================================
## Basado en el documento de especificaciones técnicas:
## references/sprint2/SCRIP S1-S6.txt (Líneas 378-564)
##
## Este bloque cubre:
## 1. Bienvenida institucional de Geo a la Sesión 4.
## 2. Escala interactiva inicial de estado de ánimo (1 al 10).
## 3. Pausa activa de Relajación Progresiva en el jardín.
## 4. Registro y reflexión del hábito: Cofre de cosas chidas y halagos.
## 5. Dinámica central 1: "Mapa de metas Digital" (4 categorías de prioridades).
## 6. Dinámica central 2: "Pasos concretos, Obstáculos y Soluciones".
## 7. Reflexiones comunitarias del grupo ("No estás solo/a": Camila, Mateo, Sofía).
## 8. Lista de comprobación semanal en la Guía Digital.
## 9. Escalas de evaluación final y exportación de telemetría clínica.
## ============================================================================

init offset = -1

# Variables de estado para el Bloque 4
default s4_categoria_meta = ""
default s4_meta_especifica = ""
default s4_pasos_seleccionados = []
default s4_obstaculo_principal = ""

label iniciar_bloque_4_s4:
    # Vinculamos la sesión al motor de telemetría como Sesión 4
    python:
        if active_patient:
            telemetria.start_session(active_patient, session_number=4)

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
    geo "¡Hola de nuevo, [active_patient.name]! Te damos la bienvenida a la Sesión 4 de AURA plus (+)."
    geo "Hoy aprenderemos a canalizar nuestras motivaciones estableciendo metas a corto plazo y creando un plan claro para alcanzarlas paso a paso."

    show geo explicativo
    geo "Antes de proyectar tus metas, liberaremos las tensiones del cuerpo con nuestra pausa de relajación."

    # -------------------------------------------------------------------------
    # 2. ESCALA INTERACTIVA INICIAL (1 AL 10)
    # -------------------------------------------------------------------------
    call screen escala_evaluacion_simple(pregunta="¿Cómo te sientes antes de iniciar la sesión?")

    # -------------------------------------------------------------------------
    # 3. PAUSA DE RELAJACIÓN PROGRESIVA EN EL JARDÍN
    # -------------------------------------------------------------------------
    scene bg jardin_relajacion with fade

    # TODO: [Minijuego Dedicado: Silueta Interactiva de Zonas Musculares]
    show geo alentador at grid_pos_center, anime_pop_in
    geo "Ubícate en una posición cómoda. Cierra suavemente los ojos o mantén la mirada en un punto fijo. Respira profundamente..."

    show geo explicativo
    geo "• Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... siente la tensión... ahora relaja."

    geo "• Brazos: Lleva los codos hacia atrás o contra el asiento haciendo fuerza... tensiona, tensiona... ahora relaja."

    geo "• Cabeza y Cuello: Lleva la cabeza hacia atrás mientras levantas tus cejas lo que más puedas... tensiona... ahora relaja."

    geo "• Ojos y Nariz: Aprieta tus párpados y arruga la nariz haciendo una mueca... tensiona... ahora relaja."

    geo "• Boca: Aprieta los dientes, labios y la lengua contra el paladar... tensiona... ahora relaja."

    geo "• Hombros y Espalda: Echa los hombros hacia atrás intentando juntar los omóplatos... tensiona... ahora relaja."

    geo "• Estómago: Encoge el estómago como si fueras a recibir un impacto... tensiona... ahora relaja."

    geo "• Piernas y Pies: Lleva los dedos de los pies hacia arriba... tensiona... y ahora dóblalos hacia abajo... tensiona... ahora relaja."

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "Siente cómo tu cuerpo se afloja y se llena de calma. Respira hondo y abre tus ojos con tranquilidad."

    # -------------------------------------------------------------------------
    # 4. REVISIÓN DE HÁBITOS DE LA SEMANA
    # -------------------------------------------------------------------------
    scene bg aula_clases with dissolve

    show geo sonriendo at grid_pos_center, anime_pop_in
    geo "En la sesión anterior guardaste tus fortalezas en el cofre de los cumplidos."
    geo "¿Qué tan frecuente leíste tus frases en voz alta durante la semana?"

    $ telemetria.iniciar_cronometro()

    menu:
        "Leí mis cumplidos en voz alta diariamente y me sentí más seguro(a).":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S4: Lectura de cumplidos diaria con seguridad",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            show anime_sparkles:
                pos (620, 220)
            geo "¡Excelente trabajo! Recordar tus virtudes te da la energía necesaria para asumir nuevos retos."

        "Los leí un par de días cuando necesité un impulso de confianza.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S4: Cumplidos usados como impulso puntual",
                asertividad=+1,
                amabilidad=+1,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "¡Muy bien aprovechado! Acudir a tus fortalezas cuando se necesita confianza es un gran reflejo de autorregulación."

        "Me costó recordar leerlos, pero me comprometo a continuar esta semana.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S4: Compromiso renovado con halagos",
                asertividad=+1,
                amabilidad=0,
                is_risk=False
            )
            show geo alentador at anime_pop_in
            geo "¡Tu compromiso y honestidad son admirables! Paso a paso iremos fortaleciendo esta constancia."

    # -------------------------------------------------------------------------
    # 5. ACTIVIDAD CENTRAL 1: MAPA DE METAS DIGITAL
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Tener metas claras nos da dirección y propósito."
    geo "En la actividad 'Mi prioridad hoy' definirás una meta personal a corto plazo y los pasos para lograrla."

    # TODO: [Minijuego Dedicado: Mapa de Metas Interactivo y Selección de Pasos]
    show geo alentador
    geo "¿En qué área te gustaría enfocar tu prioridad esta semana?"

    $ telemetria.iniciar_cronometro()
    menu:
        "Organización y Estudio (ej. repasar 20 min al día sin distracciones)":
            $ s4_categoria_meta = "Organización y Estudio"
            $ s4_meta_especifica = "Organizar mi tiempo diario de estudio para evitar estresarme antes de las evaluaciones"
            $ s4_pasos_seleccionados = ["Definir horario fijo de 25 min", "Apagar notificaciones mientras estudio", "Preparar materiales la noche anterior"]
            $ telemetria.registrar_decision("Meta S4: Estudio", +2, +1, False)

        "Salud y Bienestar Físico (ej. 30 min actividad física o mejorar sueño)":
            $ s4_categoria_meta = "Salud y Bienestar Físico"
            $ s4_meta_especifica = "Mejorar mi rutina de sueño y descansar el teléfono antes de acostarme"
            $ s4_pasos_seleccionados = ["Alarma recordatoria para pausar", "Dejar teléfono fuera de la cama 30 min antes", "Relajación muscular antes de dormir"]
            $ telemetria.registrar_decision("Meta S4: Salud", +2, +1, False)

        "Relaciones e Interacción Social (ej. tiempo en familia o platicar con un amigo)":
            $ s4_categoria_meta = "Relaciones e Interacción Social"
            $ s4_meta_especifica = "Dedicar tiempo de calidad para conversar con mi familia sin pantallas"
            $ s4_pasos_seleccionados = ["Preguntar en la cena cómo estuvo el día", "Planear una salida sencilla", "Enviar un mensaje de aprecio a alguien especial"]
            $ telemetria.registrar_decision("Meta S4: Social", +2, +2, False)

        "Crecimiento Personal y Pasatiempos (ej. dibujar, música o poner límites saludables)":
            $ s4_categoria_meta = "Crecimiento Personal y Pasatiempos"
            $ s4_meta_especifica = "Retomar un pasatiempo que me genera felicidad y cuidar mi propio espacio"
            $ s4_pasos_seleccionados = ["Reservar 25 min 2 veces por semana para mi hobbie", "Tener los materiales a la mano", "Registrar en mi Guía cómo me sentí"]
            $ telemetria.registrar_decision("Meta S4: Pasatiempos", +2, +1, False)

    show geo sonriendo at anime_hop
    geo "Has seleccionado: '[s4_categoria_meta]'."
    geo "Tus pasos definidos son:\n• [s4_pasos_seleccionados[0]]\n• [s4_pasos_seleccionados[1]]\n• [s4_pasos_seleccionados[2]]"

    # -------------------------------------------------------------------------
    # 6. ACTIVIDAD CENTRAL 2: OBSTÁCULOS Y SOLUCIONES
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Todo plan puede encontrar obstáculos en el camino. Lo importante es tener lista una solución de antemano."

    # TODO: [Minijuego Dedicado: Tarjetas Giratorias 3D de Obstáculos y Soluciones]
    show geo alentador
    geo "¿Qué dificultad podrías encontrar principalmente y cuál será tu estrategia para superarla?"

    $ telemetria.iniciar_cronometro()
    menu:
        "Se me olvida o lo postergo -> Solución: Alarma o nota visible en mi habitación":
            $ s4_obstaculo_principal = "Olvido o postergación"
            $ telemetria.registrar_decision("Obstáculo S4: Postergación superada con recordatorios", +2, +1, False)

        "Siento cansancio o pereza -> Solución: Empezar con solo 5 a 10 minutos al día":
            $ s4_obstaculo_principal = "Cansancio o pereza"
            $ telemetria.registrar_decision("Obstáculo S4: Cansancio superado con micro-pasos", +2, +1, False)

        "Me distraigo con el celular o redes -> Solución: Guardar el celular en otra habitación":
            $ s4_obstaculo_principal = "Distracción digital"
            $ telemetria.registrar_decision("Obstáculo S4: Distracción superada con límites físicos", +2, +1, False)

        "Pensamientos de 'no podré' -> Solución: Practicar autoafirmación o leer mis cumplidos":
            $ s4_obstaculo_principal = "Inseguridad de logro"
            $ telemetria.registrar_decision("Obstáculo S4: Duda superada con autoafirmación", +2, +1, False)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Grandioso! Al dividir tus objetivos en pequeños pasos y prever soluciones, alcanzarlos se vuelve mucho más sencillo."

    # -------------------------------------------------------------------------
    # 7. REFLEXIONES COMUNITARIAS ("NO ESTÁS SOLO/A")
    # -------------------------------------------------------------------------
    show geo explicativo at grid_pos_center, anime_pop_in
    geo "Conocer las metas de otros jóvenes nos inspira a perseverar en nuestros propios planes."
    geo "Leamos las experiencias del grupo:"

    geo "• Camila: 'Mi objetivo fue dedicar 15 minutos diarios a tocar la guitarra antes de empezar la tarea; me ayudó a liberar la tensión del día y a concentrarme más rápido después.'"
    geo "• Mateo: 'Mi meta fue cenar en la mesa con mi familia sin revisar el celular durante 3 días seguidos; hablar con ellos de cosas divertidas me hizo sentir más acompañado y de buen humor.'"
    geo "• Sofía: 'Mi meta fue salir a caminar 20 minutos tres tardes a la semana sin llevar el teléfono; al principio me daba flojera, pero desconectarme un rato me ayudó a despejar la mente y dormir mucho mejor.'"

    $ telemetria.iniciar_cronometro()
    menu:
        "¿Qué estrategia de tus compañeros te sirve de inspiración para cumplir tu meta?":
            pass

        "Desconectarse un momento de las pantallas para recargar la mente.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Comunidad S4: Desconexión digital",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            geo "¡Una decisión muy inteligente! Un respiro de las pantallas ayuda enormemente al descanso cerebral."

        "Usar actividades placenteras breves para equilibrar las obligaciones.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Comunidad S4: Equilibrio deber-disfrute",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "Completamente cierto. El descanso y el goce no son premios; son parte del cuidado mental indispensable."

    # -------------------------------------------------------------------------
    # 8. LISTA DE COMPROBACIÓN SEMANAL
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Tu compromiso esta semana será poner en marcha las acciones de tu plan de metas y registrar tu experiencia en la Guía Digital:"
    geo "1. Ejecución del Plan: Realizar diariamente los pasos definidos para tu meta a corto plazo."
    geo "2. Registro de Vivencia: Escribir en tu Guía Digital cómo te has sentido con esta experiencia."
    geo "3. Pausa de Relajación: Practicar el ejercicio de relajación muscular o respiración profunda."

    # -------------------------------------------------------------------------
    # 9. ESCALAS DE EVALUACIÓN FINAL Y EXPORTACIÓN CLÍNICA
    # -------------------------------------------------------------------------
    show geo alentador at anime_hop
    geo "¡Felicitaciones por completar la Sesión 4! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"

    call screen escala_evaluacion_final

    show geo sonriendo at grid_pos_center, anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 5 para trabajar tu crecimiento personal."

    # Exportación automática del reporte psicométrico de la Sesión 4
    $ export_path = exportar_telemetria()

    if export_path:
        narrator "El informe clínico de la Sesión 4 ha sido exportado exitosamente a Excel: [telemetria_ultimo_archivo_generado]"

    hide screen hud_boton_atras

    # Pantalla de cierre con +1000 de AURA
    call screen pantalla_cierre_bloque(1000, "AURA+ sube de nivel, cuida tu mente.")

    # Retorno al selector de bloques
    jump selector_bloques
