## ============================================================================
## AURA+ | BLOQUE 5 - S5: GIRO DE 180 GRADOS (CRECIMIENTO PERSONAL)
## ============================================================================
## Basado en el documento de especificaciones técnicas:
## references/sprint2/SCRIP S1-S6.txt (Líneas 581-713)
##
## Este bloque cubre:
## 1. Bienvenida institucional de Geo a la Sesión 5.
## 2. Escala interactiva inicial de estado de ánimo (1 al 10).
## 3. Pausa activa de Relajación Progresiva en el jardín.
## 4. Registro y reflexión del hábito: Cumplimiento de pasos del plan de metas.
## 5. Dinámica central: "Giro de 180 grados" (hábito a cambiar, giro positivo y acción concreta).
## 6. Reflexiones comunitarias del grupo ("No estás solo/a": Camila, Mateo, Sofía).
## 7. Lista de comprobación semanal en la Guía Digital.
## 8. Escalas de evaluación final y exportación de telemetría clínica.
## ============================================================================

init offset = -1

# Variables de estado para el Bloque 5
default s5_habito_cambio = ""
default s5_giro_positivo = ""
default s5_accion_concreta = ""

label iniciar_bloque_5_s5:
    # Vinculamos la sesión al motor de telemetría como Sesión 5
    python:
        if active_patient:
            telemetria.start_session(active_patient, session_number=5)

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
    geo "¡Te damos la bienvenida a la Sesión 5 de AURA+, [active_patient.name]!"
    geo "Hoy exploraremos el crecimiento personal mediante la dinámica Giro de 180 grados, aprendiendo a transformar hábitos o pensamientos que no te ayudan en actitudes positivas."

    show geo explicativo
    geo "Para iniciar con mente abierta, realizaremos nuestra pausa de Relajación Progresiva y registraremos tu estado de ánimo inicial."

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
    geo "• Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... tensiona, tensiona... ahora relaja."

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
    geo "Siente esa ligereza en tus músculos. Respira hondo y, cuando estés list[p_o], abre lentamente los ojos."

    # -------------------------------------------------------------------------
    # 4. REVISIÓN DE HÁBITOS DE LA SEMANA
    # -------------------------------------------------------------------------
    scene bg aula_clases with dissolve

    show geo sonriendo at grid_pos_center, anime_pop_in
    geo "En la sesión anterior diseñaste un plan para tu meta a corto plazo."
    geo "¿Cómo te sentiste al realizar los primeros pasos durante la semana?"

    $ telemetria.iniciar_cronometro()

    menu:
        "Avancé en mis pasos y me sentí satisfech[p_o] con mis logros.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S5: Avance satisfactorio en metas",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            show anime_sparkles:
                pos (620, 220)
            geo "¡Excelente trabajo! Sentir satisfacción por tus avances demuestra que cada pequeño paso cuenta."
            geo "Reconocer y celebrar tus propios logros fortalece tu confianza para seguir alcanzando todo lo que te propones. ¡Mantén esa energía!"

        "Encontré algunos obstáculos, pero ajusté mi plan para continuar.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S5: Resiliencia y ajuste de estrategia",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "¡Eso es resiliencia en acción! Ajustar tu estrategia frente a un problema es una habilidad valiosísima."
            geo "Los obstáculos no significan que hayas fallado, sino que tuviste la capacidad de recalcular el camino para seguir adelante con más sabiduría."

        "Me costó trabajo empezar, pero volveré a intentarlo esta semana.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S5: Perseverancia frente al desánimo",
                asertividad=+1,
                amabilidad=0,
                is_risk=False
            )
            show geo alentador at anime_pop_in
            geo "¡Tu disposición a volver a intentarlo es lo más importante! Es completamente normal tener días de poco ánimo o sentir que cuesta arrancar."
            geo "Lo valioso es que te das una nueva oportunidad sin juzgarte. Recuerda que el crecimiento personal es un proceso gradual a tu propio ritmo."

    show geo sonriendo at anime_hop
    geo "Sin importar en qué punto del camino te encuentres hoy, lo fundamental es que continúas aquí cuidando de ti y aprendiendo de cada experiencia."

    # -------------------------------------------------------------------------
    # 5. ACTIVIDAD CENTRAL: GIRO DE 180 GRADOS
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Transformar lo que no nos gusta requiere determinación."
    geo "En la actividad Giro de 180 grados, identificarás un aspecto que deseas cambiar y la actitud positiva opuesta para dar ese giro."

    # TODO: [Minijuego Dedicado: Brújula Interactiva Giro 180°]
    show geo alentador
    geo "¿Qué hábito o pensamiento deseas transformar esta semana?"

    $ telemetria.iniciar_cronometro()
    menu:
        "Dejar las tareas o el estudio para el último momento de la noche":
            $ s5_habito_cambio = "Dejar el estudio para el último momento"
            $ s5_giro_positivo = "Planificar mis actividades y comenzar con tiempo para evitar el estrés"
            $ s5_accion_concreta = "Avanzar 20 minutos en mis tareas al llegar a casa antes de revisar redes sociales"
            $ telemetria.registrar_decision("Giro 180 S5: Procrastinación académica", +2, +1, False)

        "Reaccionar con enojo, gritar o responder de mala gana ante críticas":
            $ s5_habito_cambio = "Reaccionar con enojo o responder de mala gana"
            $ s5_giro_positivo = "Escuchar con serenidad, hacer una pausa para calmarme y responder con respeto"
            $ s5_accion_concreta = "Respirar 3 veces profundamente o pedir 2 minutos a solas antes de contestar"
            $ telemetria.registrar_decision("Giro 180 S5: Reactividad emocional", +2, +2, False)

        "Pensar frecuentemente 'no puedo', 'me va a salir mal' o compararme":
            $ s5_habito_cambio = "Pensamientos negativos de 'no puedo' o comparación"
            $ s5_giro_positivo = "Confiar en mis capacidades, valorar mi esfuerzo y ver errores como aprendizajes"
            $ s5_accion_concreta = "Cambiar en mi mente 'no puedo' por 'voy a intentarlo paso a paso'"
            $ telemetria.registrar_decision("Giro 180 S5: Diálogo interno negativo", +2, +1, False)

        "Aislarme en mi cuarto y responder con desinterés a mi familia":
            $ s5_habito_cambio = "Aislamiento y desinterés familiar"
            $ s5_giro_positivo = "Mantener una actitud abierta, colaborativa y dispuesta a convivir"
            $ s5_accion_concreta = "Salir de mi habitación para cenar en la mesa y compartir una anécdota de mi día"
            $ telemetria.registrar_decision("Giro 180 S5: Aislamiento social", +2, +2, False)

        "Quedarme desvelándome con el celular en la cama hasta muy tarde":
            $ s5_habito_cambio = "Desvelo excesivo con el celular"
            $ s5_giro_positivo = "Priorizar mi descanso y cuidar mi energía con mejores hábitos de sueño"
            $ s5_accion_concreta = "Dejar el teléfono fuera de mi alcance 30 minutos antes de acostarme"
            $ telemetria.registrar_decision("Giro 180 S5: Higiene de sueño", +2, +1, False)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Excelente decisión! Reconocer lo que podemos mejorar es el primer paso para crecer como persona."
    geo "Tu Giro de 180°:\n• Giro positivo: [s5_giro_positivo]\n• Acción concreta: [s5_accion_concreta]"

    # -------------------------------------------------------------------------
    # 6. REFLEXIONES COMUNITARIAS ("NO ESTÁS SOLO/A")
    # -------------------------------------------------------------------------
    show geo explicativo at grid_pos_center, anime_pop_in
    geo "Socializar y conocer los giros de otros compañeros nos ayuda a recordar que el cambio personal es compartido."
    geo "Leamos sus experiencias:"

    geo "• Camila: 'Decidí cambiar mi hábito de responder de mala gana a mis papás; dar el giro de 180° me ayudó a tener una semana más tranquila en casa.'"
    geo "• Mateo: 'Transformé mi pensamiento de \"no puedo\" por \"voy a intentarlo paso a paso\" y me sentí con menos miedo.'"
    geo "• Sofía: 'Dejé de desvelarme con el celular en la cama y empecé a dejarlo lejos antes de dormir; descansar bien me ayudó a andar de mejor humor y con mucha más energía en la escuela.'"

    $ telemetria.iniciar_cronometro()
    menu:
        "¿Cómo te sientes al tomar la iniciativa de cambiar un aspecto personal?":
            pass

        "Con motivación y esperanza de que las cosas pueden mejorar con constancia.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Giro 180 S5: Motivación de cambio",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            geo "¡Esa motivación es tu mayor motor! Confía en tu capacidad de transformar tus días."

        "Tranquil[p_o] de saber que puedo ir a mi propio ritmo sin exigirme perfección.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Giro 180 S5: Ritmo propio y autocompasión",
                asertividad=+2,
                amabilidad=+2,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "Una actitud muy madura. El cambio real no es perfecto ni instantáneo; es constante."

    # -------------------------------------------------------------------------
    # 7. LISTA DE COMPROBACIÓN SEMANAL
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Tu tarea esta semana será registrar en tu Guía Digital las acciones que has empezado a cambiar para lograr tu transformación:"
    geo "1. Acciones de cambio: Anotar las conductas diferentes que realizaste en la semana."
    geo "2. Registro emocional: Describir cómo te has sentido con esta experiencia de transformación."
    geo "3. Pausa de relajación: Practicar tu rutina de relajación o respiración."

    # -------------------------------------------------------------------------
    # 8. ESCALAS DE EVALUACIÓN FINAL Y EXPORTACIÓN CLÍNICA
    # -------------------------------------------------------------------------
    show geo alentador at anime_hop
    geo "¡Felicitaciones por completar la Sesión 5! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"

    call screen escala_evaluacion_final

    show geo sonriendo at grid_pos_center, anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Felicitaciones por completar la Sesión 5! Nos vemos en el próximo módulo para explorar el control emocional y la capacidad de disfrute."

    # Exportación automática del reporte psicométrico de la Sesión 5
    $ export_path = exportar_telemetria()

    if export_path:
        narrator "El informe clínico de la Sesión 5 ha sido exportado exitosamente a Excel: [telemetria_ultimo_archivo_generado]"

    hide screen hud_boton_atras

    # Pantalla de cierre con +1000 de AURA
    call screen pantalla_cierre_bloque(1000, "AURA+ sube de nivel, cuida tu mente.")

    # Retorno al selector de bloques
    jump selector_bloques
