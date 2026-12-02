## ============================================================================
## AURA+ | BLOQUE 2 - S2: FORTALECIENDO EL OPTIMISMO Y LA LÍNEA DE VIDA POSITIVA
## ============================================================================
## Basado en el documento de especificaciones técnicas:
## references/sprint2/SCRIP S1-S6.txt (Líneas 118-260)
##
## Este bloque cubre:
## 1. Bienvenida institucional de Geo a la Sesión 2.
## 2. Pausa activa de Relajación Progresiva (8 grupos musculares en el jardín).
## 3. Registro y reflexión del hábito: Urna de Pensamientos Positivos.
## 4. Línea de Tiempo Positiva (Infancia, Secundaria, Actualidad).
## 5. Detector de Optimismo (Identificación de evento positivo presente).
## 6. Reflexiones comunitarias del grupo ("No estás solo/a": Camila, Mateo, Sofía).
## 7. Lista de comprobación semanal en la Guía Digital.
## 8. Escalas de evaluación final y exportación de telemetría clínica.
## ============================================================================

init offset = -1

# Variables de estado para el Bloque 2
default s2_hito_infancia = ""
default s2_hito_secundaria = ""
default s2_hito_actualidad = ""
default s2_optimismo_hecho = ""
default s2_optimismo_sentimiento = ""

label iniciar_bloque_2_s2:
    # Vinculamos la sesión al motor de telemetría como Sesión 2
    python:
        if active_patient:
            telemetria.start_session(active_patient, session_number=2)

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
    geo "¡Hola de nuevo, [active_patient.name]! Qué alegría tenerte de vuelta en el programa digital AURA plus (+)."
    geo "Hoy iniciaremos nuestra Sesión 2, enfocada en entrenar nuestra mente para reconocer lo positivo de nuestra historia y cultivar el optimismo."

    show geo explicativo
    geo "Antes de explorar tus recuerdos, prepararemos nuestro cuerpo y mente liberando tensiones acumuladas a través de un ejercicio de Relajación Progresiva."

    # -------------------------------------------------------------------------
    # 2. PAUSA DE RELAJACIÓN PROGRESIVA EN EL JARDÍN
    # -------------------------------------------------------------------------
    scene bg jardin_relajacion with fade

    # TODO: [Minijuego Dedicado: Silueta Interactiva de Zonas Musculares con retroalimentación cromática Rojo/Azul]
    show geo alentador at grid_pos_center, anime_pop_in
    geo "Ubícate en una posición cómoda. Cierra suavemente los ojos o mantén la mirada en un punto fijo. Respira profundamente..."

    # Guía de los 8 grupos musculares
    show geo explicativo
    geo "Manos: Empuña fuertemente tus dedos y aprieta tus manos con fuerza... siente la tensión... 1, 2, 3... ahora suelta y relaja."

    geo "Brazos: Lleva los codos hacia atrás o contra el asiento haciendo fuerza... tensiona, tensiona... y ahora relaja."

    geo "Cabeza y Cuello: Lleva la cabeza hacia atrás mientras levantas tus cejas lo más que puedas... tensiona... y relaja."

    geo "Ojos y Nariz: Aprieta tus párpados y arruga la nariz haciendo una mueca... siente el esfuerzo... y ahora relaja."

    geo "Boca y Mandíbula: Aprieta los dientes, labios y la lengua contra el paladar... tensiona... y relaja."

    geo "Hombros y Espalda: Echa los hombros hacia atrás intentando juntar los omóplatos... tensiona con firmeza... y ahora relaja."

    geo "Estómago: Encoge el estómago como si fueras a recibir un impacto... aguanta un segundo... y relaja completamente."

    geo "Piernas y Pies: Lleva los dedos de los pies hacia arriba... tensiona... y ahora dóblalos hacia abajo... tensiona... ahora relaja."

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "Disfruta de esta sensación de tranquilidad. Respira hondo y, cuando estés list[p_o], abre los ojos."

    # -------------------------------------------------------------------------
    # 3. REVISIÓN DE HÁBITOS: URNA DE PENSAMIENTOS POSITIVOS
    # -------------------------------------------------------------------------
    scene bg aula_clases with dissolve

    show geo sonriendo at grid_pos_center, anime_pop_in
    geo "En la sesión anterior guardaste frases de ánimo en tu frasco de Pensamientos Positivos."
    geo "¿Qué tan útil te resultó leerlas durante la semana?"

    # Inicio de telemetría para toma de decisión reflexiva
    $ telemetria.iniciar_cronometro()

    menu:
        "Las leí en voz alta diariamente y me dieron tranquilidad.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S2: Lectura diaria en voz alta",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            show anime_sparkles:
                pos (620, 220)
            geo "¡Qué fantástico resultado! Leer tus frases en voz alta todos los días es una forma muy poderosa de reforzar tu autoestima y entrenar a tu mente para enfocarse en lo positivo."
            geo "Experimentar esa tranquilidad es la recompensa de tu constancia. ¡Sigue alimentando ese gran hábito!"

        "Las leí un par de días cuando me sentí estresad[p_o].":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S2: Lectura en momentos de estrés",
                asertividad=+1,
                amabilidad=+1,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "¡Excelente uso de tus recursos! Acudir a tus frases de ánimo justo en los momentos de estrés demuestra una gran capacidad para autorregularte y cuidar tu bienestar."
            geo "Recuerda que tu frasco es precisamente una herramienta de apoyo disponible siempre que necesites un respiro."

        "Me costó recordar leerlas, pero quiero volver a intentarlo.":
            $ telemetria.registrar_decision(
                choice_text="Revisión Hábito S2: Dificultad pero disposición a reintentar",
                asertividad=+1,
                amabilidad=0,
                is_risk=False
            )
            show geo alentador at anime_pop_in
            geo "¡Tu disposición a volver a intentarlo vale muchísimo! Construir un hábito nuevo toma tiempo y es completamente normal que al principio se nos olvide."
            geo "Lo verdaderamente importante es que te tratas con paciencia y te das una nueva oportunidad. ¡Vamos paso a paso!"

    show geo explicativo
    geo "Recuerda que entrenar el pensamiento positivo es un hábito que se fortalece poco a poco."

    # -------------------------------------------------------------------------
    # 4. ACTIVIDAD CENTRAL: LÍNEA DE TIEMPO POSITIVA
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Nuestra mente a veces recuerda primero los momentos difíciles."
    geo "Hoy utilizaremos la Línea de Tiempo Positiva para enfocar nuestra atención únicamente en tus vivencias agradables, logros y momentos alegres."

    # TODO: [Minijuego Dedicado: Línea de Tiempo Interactiva Desplegable con Estrellas de Hitos]
    show geo alentador
    geo "Pensemos en tres momentos representativos de tu camino:"

    $ s2_hito_infancia = renpy.input("1. Infancia: Escribe un recuerdo alegre o un logro escolar:", default="Un juego divertido con mis amigos o un día de fiesta", length=80)
    $ s2_hito_secundaria = renpy.input("2. Etapa Escolar / Secundaria: Escribe un momento divertido o una amistad especial:", default="Una tarde de risas en el recreo con compañeros", length=80)
    $ s2_hito_actualidad = renpy.input("3. Etapa Reciente: Escribe un evento positivo de los últimos meses:", default="Aprender algo nuevo o compartir tiempo agradable", length=80)

    show geo sonriendo at anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Excelente! Cada estrella en tu línea representa tu capacidad para experimentar alegría y superar retos."

    # -------------------------------------------------------------------------
    # 5. DETECTOR DE OPTIMISMO
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "El optimismo también se practica en el presente. Con el Detector de Optimismo, identificaremos un hecho positivo que te haya ocurrido el día de hoy."

    # TODO: [Minijuego Dedicado: Detector de Optimismo con Tarjetas de Hechos Cotidianos]
    $ s2_optimismo_hecho = renpy.input("¿Qué situación positiva ocurrió hoy? (ej. una plática amena, un buen desayuno, entender un tema):", default="Una conversación tranquila y tomarme un tiempo para mí", length=80)
    $ s2_optimismo_sentimiento = renpy.input("¿Cómo te hizo sentir ese momento?:", default="Con tranquilidad y energía positiva", length=80)

    show geo alentador at anime_hop
    geo "Aprender a valorar estos detalles cotidianos construye un 'escudo' de bienestar frente al estrés."

    # -------------------------------------------------------------------------
    # 6. REFLEXIONES COMUNITARIAS ("NO ESTÁS SOLO/A")
    # -------------------------------------------------------------------------
    show geo explicativo at grid_pos_center, anime_pop_in
    geo "Socializar nuestras reflexiones nos ayuda a notar que todos compartimos momentos valiosos."
    geo "Escuchemos lo que compartieron otros jóvenes en AURA+:"

    # Testimonios comunitarios
    geo "Camila: 'Pensé que no tenía recuerdos felices, pero al armar la línea me di cuenta de que sí he vivido momentos muy bonitos.'"
    geo "Mateo: 'Poner cosas sencillas como reírme con un amigo me hizo sentir que mi día valió la pena.'"
    geo "Sofía: 'Reconocer lo bueno que me pasa cada día me ayuda a no sentirme abrumada por los problemas.'"

    $ telemetria.iniciar_cronometro()
    menu:
        "¿Qué aprendizaje o perspectiva positiva te llevas al leer a tus compañeros?":
            pass

        "Que todos tenemos momentos valiosos aunque a veces los olvidemos.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Comunidad S2: Reconocer valor compartido",
                asertividad=+2,
                amabilidad=+2,
                is_risk=False
            )
            show geo sonriendo at anime_hop
            geo "¡Exacto! Todos pasamos por rachas difíciles, pero nuestros momentos luminosos siempre siguen ahí."

        "Que las pequeñas cosas cotidianas tienen un impacto enorme en el bienestar.":
            $ telemetria.registrar_decision(
                choice_text="Reflexión Comunidad S2: Valorar detalles cotidianos",
                asertividad=+2,
                amabilidad=+1,
                is_risk=False
            )
            show geo alentador at anime_hop
            geo "Completamente de acuerdo. El bienestar se construye con esos pequeños granos de arena."

    # -------------------------------------------------------------------------
    # 7. LISTA DE COMPROBACIÓN SEMANAL
    # -------------------------------------------------------------------------
    show geo explicativo at anime_pop_in
    geo "Para mantener activos estos aprendizajes durante la semana, realizaremos tres actividades en tu Guía Digital:"
    geo "1. Relajación Progresiva: Realizar el ejercicio de respiración y tensión muscular diariamente."
    geo "2. Frases Visibles: Colocar tus frases positivas en lugares donde las veas todos los días."
    geo "3. Registro Diario: Anotar al menos un hecho positivo cada día en tu Guía Digital."

    # -------------------------------------------------------------------------
    # 8. ESCALAS DE EVALUACIÓN FINAL Y EXPORTACIÓN CLÍNICA
    # -------------------------------------------------------------------------
    show geo alentador at anime_hop
    geo "¡Felicitaciones por completar la Sesión 2! Antes de terminar, responde brevemente a estas preguntas en tu pantalla:"

    # Se despliega el screen de 4 escalas (1 al 10)
    call screen escala_evaluacion_final

    show geo sonriendo at grid_pos_center, anime_hop
    show anime_sparkles:
        pos (620, 220)
    geo "¡Grandioso trabajo! Tus registros han quedado guardados. Nos vemos en la Sesión 3 para trabajar en la autoaceptación y el reflejo en el espejo."

    # Exportación automática del reporte psicométrico de la Sesión 2
    $ export_path = exportar_telemetria()

    if export_path:
        narrator "El informe clínico de la Sesión 2 ha sido exportado exitosamente a Excel: [telemetria_ultimo_archivo_generado]"

    hide screen hud_boton_atras

    # Pantalla de cierre con +1000 de AURA
    call screen pantalla_cierre_bloque(1000, "AURA+ sube de nivel, cuida tu mente.")

    # Retorno al selector de bloques
    jump selector_bloques
