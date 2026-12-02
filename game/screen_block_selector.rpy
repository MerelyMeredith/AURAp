## ============================================================================
## AURA+ | SELECTOR DE BLOQUES Y SESIONES CLÍNICAS (CUADRÍCULA 192x108)
## ============================================================================
## Esta pantalla permite al profesional y al paciente seleccionar libremente
## qué bloque o sesión trabajar del programa AURA+:
## - PRÓLOGO: S0 Entrenamiento para la Interacción en el Software
## - BLOQUE 1: S1 Introducción al Programa AURA+ y Regulación Emocional
## - BLOQUE 2: S2 Fortaleciendo el Optimismo y la Línea de Vida Positiva
## - BLOQUE 3: S3 Autoaceptación y el Reflejo en el Espejo
## - BLOQUE 4: S4 Mi Prioridad Hoy (Cumplimiento de Metas)
## - BLOQUE 5: S5 Giro de 180 Grados (Crecimiento Personal)
## - BLOQUE 6: S6 Control Emocional (Mis Gustos al Rescate y Goce)
## ============================================================================

init offset = -1

style block_selector_text is gui_text:
    font gui.interface_text_font

style block_selector_button_text is gui_button_text:
    font gui.interface_text_font

style block_selector_label_text is gui_label_text:
    font gui.interface_text_font

screen block_selector_screen():
    tag menu
    modal True
    style_prefix "block_selector"

    # Fondo clínico oscuro
    add Solid("#090f1d", xsize=1920, ysize=1080)

    # 1. Barra Superior con Datos del Paciente Activo (gx=8, gy=4, gw=176, gh=8) -> (80, 40, 1760, 80)
    frame:
        pos (80, 40)
        xsize 1760
        ysize 80
        background Solid("#161f30")
        padding (25, 15)

        hbox:
            align (0.5, 0.5)
            spacing 40

            text "AURA+":
                size 28
                bold True
                color "#38bdf8"
                yalign 0.5

            if active_patient:
                text "PACIENTE: [active_patient.name] ([active_patient.age] años)":
                    size 20
                    bold True
                    color "#f1f5f9"
                    yalign 0.5

                text "ID: [active_patient.patient_id]":
                    size 16
                    color "#94a3b8"
                    yalign 0.5

                text "Identidad: [p_genero_nombre]":
                    size 16
                    color "#2dd4bf"
                    yalign 0.5

            button:
                xsize 220
                ysize 46
                background Solid("#334155")
                hover_background Solid("#e11d48")
                yalign 0.5
                action [
                    Hide("block_selector_screen"),
                    Show("patient_manager_screen")
                ]
                text "Cambiar Paciente":
                    align (0.5, 0.5)
                    size 15
                    bold True
                    color "#ffffff"

    # 2. Encabezado Central (gx=16, gy=14, gw=160, gh=6) -> (160, 135, 1600, 60)
    vbox:
        pos (160, 135)
        xsize 1600
        spacing 4

        text "SELECTOR DE BLOQUES Y MÓDULOS DE ACOMPAÑAMIENTO":
            size 26
            bold True
            color "#f8fafc"
            xalign 0.5

        text "Desliza horizontalmente para seleccionar el bloque asignado por el profesional de salud:":
            size 15
            color "#94a3b8"
            xalign 0.5

    # 3. Viewport Horizontal con Tarjetas de los Bloques (S0 a S6)
    # Cuadrícula 192x108: gx=6, gy=21, gw=180, gh=72 -> pos (60, 210), xsize 1800, ysize 720
    frame:
        pos (60, 210)
        xsize 1800
        ysize 720
        background None
        padding (0, 0)

        viewport:
            scrollbars "horizontal"
            mousewheel True
            draggable True
            pagekeys True
            side_xalign 0.5

            hbox:
                spacing 25
                xoffset 15

                # -------------------------------------------------------------
                # TARJETA 0: PRÓLOGO (S0)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "🎮 PRÓLOGO":
                            size 22
                            bold True
                            color "#38bdf8"
                            xalign 0.5

                        text "S0: Entrenamiento":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Aprende a navegar en Point-and-Click sin teclado. Explora el patio, entra al aula y resuelve el dilema con David sobre la tarea de matemáticas.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Modos: Point-and-Click" size 13 color "#2dd4bf"
                            text "✦ Decisión: Amigo David" size 13 color "#60a5fa"
                            text "✦ Telemetría: Latencia" size 13 color "#a78bfa"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#0284c7")
                            hover_background Solid("#38bdf8")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_prologo_s0")
                            ]
                            text "Iniciar Prólogo (S0)":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

                # -------------------------------------------------------------
                # TARJETA 1: BLOQUE 1 (S1)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "🌱 SESIÓN 1":
                            size 22
                            bold True
                            color "#10b981"
                            xalign 0.5

                        text "S1: Introducción":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Bienvenida institucional con Geo, tarjeta de presentación, pizarrón de metas y acuerdos. Respiración 4x4 con Ygritte y urna de pensamientos.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Guía: Geo (3 Ejes)" size 13 color "#2dd4bf"
                            text "✦ Regulación: 4x4 (Ygritte)" size 13 color "#a855f7"
                            text "✦ Tarea: Urna de frases" size 13 color "#facc15"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#059669")
                            hover_background Solid("#10b981")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_1_s1")
                            ]
                            text "Iniciar Sesión 1":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

                # -------------------------------------------------------------
                # TARJETA 2: BLOQUE 2 (S2)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "☀️ SESIÓN 2":
                            size 22
                            bold True
                            color "#f59e0b"
                            xalign 0.5

                        text "S2: Optimismo y Vida":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Pausa de Relajación Progresiva (8 zonas musculares). Reconstruye tu Línea de Tiempo Positiva y detecta lo favorable con el Detector de Optimismo.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Relajación: 8 Músculos" size 13 color "#2dd4bf"
                            text "✦ Hitos: Línea de Tiempo" size 13 color "#f59e0b"
                            text "✦ Presente: Detector Diario" size 13 color "#38bdf8"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#d97706")
                            hover_background Solid("#f59e0b")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_2_s2")
                            ]
                            text "Iniciar Sesión 2":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

                # -------------------------------------------------------------
                # TARJETA 3: BLOQUE 3 (S3)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "🪞 SESIÓN 3":
                            size 22
                            bold True
                            color "#a855f7"
                            xalign 0.5

                        text "S3: Autoaceptación":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Conecta con tu valor en el reflejo del espejo luminoso. Guarda tus fortalezas en el cofre de cosas chidas y redacta 3 halagos personales.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Espejo: Reflejo Positivo" size 13 color "#a855f7"
                            text "✦ Virtudes: Cofre Digital" size 13 color "#facc15"
                            text "✦ Diálogo: 3 Halagos" size 13 color "#2dd4bf"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#7c3aed")
                            hover_background Solid("#a855f7")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_3_s3")
                            ]
                            text "Iniciar Sesión 3":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

                # -------------------------------------------------------------
                # TARJETA 4: BLOQUE 4 (S4)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "🎯 SESIÓN 4":
                            size 22
                            bold True
                            color "#3b82f6"
                            xalign 0.5

                        text "S4: Mi Prioridad Hoy":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Define tus metas a corto plazo en el Mapa Digital (Estudio, Salud, Familia, Pasatiempos). Diseña pasos concretos y supera posibles obstáculos.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Metas: 4 Categorías" size 13 color "#3b82f6"
                            text "✦ Plan: Pasos Semanales" size 13 color "#10b981"
                            text "✦ Obstáculos y Soluciones" size 13 color "#facc15"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#2563eb")
                            hover_background Solid("#3b82f6")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_4_s4")
                            ]
                            text "Iniciar Sesión 4":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

                # -------------------------------------------------------------
                # TARJETA 5: BLOQUE 5 (S5)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "🔄 SESIÓN 5":
                            size 22
                            bold True
                            color "#14b8a6"
                            xalign 0.5

                        text "S5: Giro de 180 Grados":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Aprende a transformar hábitos que no te ayudan (procrastinación, enojo, desvelo, aislamiento) en actitudes positivas y acciones concretas.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Dinámica: Giro 180°" size 13 color "#14b8a6"
                            text "✦ Cambio: Acción Concreta" size 13 color "#facc15"
                            text "✦ Resiliencia Personal" size 13 color "#38bdf8"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#0d9488")
                            hover_background Solid("#14b8a6")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_5_s5")
                            ]
                            text "Iniciar Sesión 5":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

                # -------------------------------------------------------------
                # TARJETA 6: BLOQUE 6 (S6)
                # -------------------------------------------------------------
                frame:
                    xsize 380
                    ysize 670
                    background Solid("#111827")
                    padding (24, 22)

                    vbox:
                        spacing 14
                        align (0.5, 0.0)

                        text "🎨 SESIÓN 6":
                            size 22
                            bold True
                            color "#ec4899"
                            xalign 0.5

                        text "S6: Control Emocional":
                            size 17
                            bold True
                            color "#f1f5f9"
                            xalign 0.5
                            text_align 0.5

                        add Solid("#1f2937", xsize=330, ysize=3) xalign 0.5

                        text "Entrenamiento Autógeno de calor reparador. Arma tu Kit de Recarga Emocional con tus gustos favoritos y evoca tu último recuerdo alegre.":
                            size 14
                            color "#cbd5e1"
                            justify True

                        vbox:
                            spacing 5
                            text "✦ Autógeno: Calor y Calma" size 13 color "#ec4899"
                            text "✦ Kit: Recarga Emocional" size 13 color "#facc15"
                            text "✦ Evocación: Memoria Feliz" size 13 color "#2dd4bf"

                        null ysize 50

                        button:
                            xsize 330
                            ysize 52
                            xalign 0.5
                            background Solid("#db2777")
                            hover_background Solid("#ec4899")
                            action [
                                Hide("block_selector_screen"),
                                Jump("iniciar_bloque_6_s6")
                            ]
                            text "Iniciar Sesión 6":
                                align (0.5, 0.5)
                                size 16
                                bold True
                                color "#ffffff"

    # 4. Pie de Pantalla: Botón Volver al Menú Principal
    button:
        pos (800, 960)
        xsize 320
        ysize 50
        background Solid("#1e293b")
        hover_background Solid("#334155")
        action [
            Hide("block_selector_screen"),
            Return()
        ]
        text "← Menú Principal de Inicio":
            align (0.5, 0.5)
            size 16
            bold True
            color "#cbd5e1"
