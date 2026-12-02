## ============================================================================
## AURA+ | HUD DE NAVEGACIÓN Y BOTÓN DE ATRÁS (CUADRÍCULA 192x108)
## ============================================================================
## Proporciona al paciente y terapeuta un botón accesible de "Atrás" en pantalla
## durante la ejecución de los bloques narrativos y de exploración.
## Permite pausar o regresar al Selector de Bloques con confirmación previa.
## ============================================================================

init offset = -1

style hud_nav_text is gui_text:
    font gui.interface_text_font

style hud_nav_button_text is gui_button_text:
    font gui.interface_text_font

style modal_confirm_text is gui_text:
    font gui.interface_text_font

style modal_confirm_button_text is gui_button_text:
    font gui.interface_text_font

## ----------------------------------------------------------------------------
## 1. PANTALLA HUD: BOTÓN ATRÁS PERMANENTE
## ----------------------------------------------------------------------------
## Coordenadas estrictas de cuadrícula 192x108:
## gx=4, gy=4, gw=18, gh=5 -> pos (40, 40), xsize 180, ysize 50
screen hud_boton_atras():
    zorder 90
    style_prefix "hud_nav"

    button:
        pos (40, 40)
        xsize 180
        ysize 50
        background Solid("#0f172acc")
        hover_background Solid("#1e293bcc")
        tooltip "Volver al Selector de Bloques / Menú de Sesiones"
        action Show("modal_confirmar_regreso_bloques")

        hbox:
            align (0.5, 0.5)
            spacing 8
            text "←":
                size 22
                bold True
                color "#38bdf8"
            text "Menú Bloques":
                size 15
                bold True
                color "#f1f5f9"


## ----------------------------------------------------------------------------
## 2. MODAL DE CONFIRMACIÓN PARA VOLVER AL SELECTOR DE BLOQUES
## ----------------------------------------------------------------------------
## Coordenadas de cuadrícula 192x108: gx=56, gy=32, gw=80, gh=44 -> pos (560, 320), xsize 800, ysize 440
screen modal_confirmar_regreso_bloques():
    modal True
    zorder 105
    style_prefix "modal_confirm"

    add Solid("#000000cc")

    frame:
        pos (560, 320)
        xsize 800
        ysize 440
        padding (35, 30)
        background Solid("#161f30")

        vbox:
            spacing 20
            align (0.5, 0.5)

            text "VOLVER AL SELECTOR DE SESIONES":
                size 24
                bold True
                color "#38bdf8"
                xalign 0.5

            text "¿Deseas pausar esta sesión y regresar a la pantalla de selección de bloques?\n\nTu perfil actual ([active_patient.name if active_patient else 'Invitado']) se mantendrá activo.":
                size 17
                color "#cbd5e1"
                justify True
                xalign 0.5

            hbox:
                align (0.5, 0.5)
                spacing 30

                # Botón de Confirmación (gx=26, gy=5 -> 260x50 px)
                button:
                    xsize 260
                    ysize 50
                    background Solid("#e11d48")
                    hover_background Solid("#f43f5e")
                    action [
                        Hide("modal_confirmar_regreso_bloques"),
                        Hide("hud_boton_atras"),
                        Jump("selector_bloques")
                    ]
                    text "Sí, Salir al Menú":
                        align (0.5, 0.5)
                        size 16
                        bold True
                        color "#ffffff"

                # Botón de Cancelar / Continuar (gx=26, gy=5 -> 260x50 px)
                button:
                    xsize 260
                    ysize 50
                    background Solid("#0284c7")
                    hover_background Solid("#38bdf8")
                    action Hide("modal_confirmar_regreso_bloques")
                    text "Continuar Sesión":
                        align (0.5, 0.5)
                        size 16
                        bold True
                        color "#ffffff"


## ----------------------------------------------------------------------------
## 3. PANTALLA MODAL DE CIERRE DE BLOQUE (+1000 DE AURA)
## ----------------------------------------------------------------------------
## Cuadrícula 192x108: gx=46, gy=24, gw=100, gh=60 -> pos (460, 240), xsize 1000, ysize 600
screen pantalla_cierre_bloque(puntos=1000, lema="AURA+ sube de nivel, cuida tu mente."):
    modal True
    zorder 110
    style_prefix "modal_confirm"

    add Solid("#000000ee")

    frame:
        pos (460, 240)
        xsize 1000
        ysize 600
        padding (50, 40)
        background Solid("#0f172a")

        vbox:
            spacing 26
            align (0.5, 0.5)

            text "¡SESIÓN COMPLETADA!":
                size 26
                bold True
                color "#38bdf8"
                xalign 0.5

            text "+ [puntos] DE AURA":
                size 54
                bold True
                color "#facc15"
                xalign 0.5

            text "\"[lema]\"":
                size 22
                italic True
                color "#e2e8f0"
                xalign 0.5

            null ysize 20

            textbutton "Continuar al Menú Principal":
                xsize 440
                ysize 60
                xalign 0.5
                background Solid("#059669")
                hover_background Solid("#10b981")
                text_align (0.5, 0.5)
                text_size 18
                text_bold True
                text_color "#ffffff"
                action [Hide("pantalla_cierre_bloque"), Return(True)]


## ----------------------------------------------------------------------------
## 4. ESCALA INTERACTIVA DE ESTADO DE ÁNIMO (1 AL 10)
## ----------------------------------------------------------------------------
## Cuadrícula 192x108: gx=46, gy=26, gw=100, gh=56 -> pos (460, 260), xsize 1000, ysize 560
screen escala_evaluacion_simple(pregunta="¿Cómo te sientes antes de iniciar la sesión?", min_label="1 - Mal", max_label="10 - Bien"):
    modal True
    zorder 100
    style_prefix "modal_confirm"

    add Solid("#000000cc")

    frame:
        pos (460, 260)
        xsize 1000
        ysize 560
        background Solid("#1b2434")
        padding (40, 35)

        vbox:
            spacing 24
            align (0.5, 0.5)

            text "[pregunta]":
                size 24
                bold True
                color "#facc15"
                xalign 0.5
                text_align 0.5

            text "Selecciona un valor en la escala para registrar tu estado de ánimo:":
                size 16
                color "#cbd5e1"
                xalign 0.5

            hbox:
                spacing 10
                xalign 0.5

                for i in range(1, 11):
                    button:
                        xsize 80
                        ysize 70
                        background (Solid("#0284c7") if i <= 5 else Solid("#059669"))
                        hover_background Solid("#38bdf8")
                        action [
                            Function(telemetria.registrar_decision, f"Evaluación de ánimo ({pregunta}): {i}/10", +1 if i >= 6 else 0, 0, False),
                            Hide("escala_evaluacion_simple"),
                            Return(i)
                        ]
                        text "[i]":
                            align (0.5, 0.5)
                            size 22
                            bold True
                            color "#ffffff"

            hbox:
                xsize 890
                xalign 0.5
                text "[min_label]":
                    size 14
                    color "#94a3b8"
                    xalign 0.0
                null width 500
                text "[max_label]":
                    size 14
                    color "#94a3b8"
                    xalign 1.0


## ----------------------------------------------------------------------------
## 5. ESCALAS DE EVALUACIÓN FINAL DE LA SESIÓN (4 PREGUNTAS DEL 1 AL 10)
## ----------------------------------------------------------------------------
default eval_final_p1 = 8
default eval_final_p2 = 9
default eval_final_p3 = 9
default eval_final_p4 = 8

screen escala_evaluacion_final():
    modal True
    zorder 100
    style_prefix "modal_confirm"

    add Solid("#000000cc")

    frame:
        pos (360, 160)
        xsize 1200
        ysize 760
        background Solid("#161f30")
        padding (40, 30)

        vbox:
            spacing 18
            align (0.5, 0.5)

            text "EVALUACIÓN FINAL DE LA SESIÓN":
                size 24
                bold True
                color "#38bdf8"
                xalign 0.5

            text "Por favor califica del 1 al 10 los siguientes aspectos de tu experiencia:":
                size 15
                color "#cbd5e1"
                xalign 0.5

            # Pregunta 1
            vbox:
                spacing 4
                text "¿Cómo te sientes después de la sesión? (1 = Mal, 10 = Bien)":
                    size 15 bold True color "#e2e8f0"
                hbox:
                    spacing 6
                    for v in range(1, 11):
                        button:
                            xsize 70
                            ysize 40
                            background (Solid("#0284c7") if eval_final_p1 == v else Solid("#334155"))
                            hover_background Solid("#38bdf8")
                            action SetVariable("eval_final_p1", v)
                            text "[v]" align (0.5, 0.5) size 14 color "#ffffff"

            # Pregunta 2
            vbox:
                spacing 4
                text "¿Han sido claros los contenidos de hoy?":
                    size 15 bold True color "#e2e8f0"
                hbox:
                    spacing 6
                    for v in range(1, 11):
                        button:
                            xsize 70
                            ysize 40
                            background (Solid("#059669") if eval_final_p2 == v else Solid("#334155"))
                            hover_background Solid("#10b981")
                            action SetVariable("eval_final_p2", v)
                            text "[v]" align (0.5, 0.5) size 14 color "#ffffff"

            # Pregunta 3
            vbox:
                spacing 4
                text "¿Se entendieron bien las actividades?":
                    size 15 bold True color "#e2e8f0"
                hbox:
                    spacing 6
                    for v in range(1, 11):
                        button:
                            xsize 70
                            ysize 40
                            background (Solid("#059669") if eval_final_p3 == v else Solid("#334155"))
                            hover_background Solid("#10b981")
                            action SetVariable("eval_final_p3", v)
                            text "[v]" align (0.5, 0.5) size 14 color "#ffffff"

            # Pregunta 4
            vbox:
                spacing 4
                text "¿Crees que podrás aplicar lo aprendido en tu día a día?":
                    size 15 bold True color "#e2e8f0"
                hbox:
                    spacing 6
                    for v in range(1, 11):
                        button:
                            xsize 70
                            ysize 40
                            background (Solid("#7c3aed") if eval_final_p4 == v else Solid("#334155"))
                            hover_background Solid("#a855f7")
                            action SetVariable("eval_final_p4", v)
                            text "[v]" align (0.5, 0.5) size 14 color "#ffffff"

            null ysize 10

            textbutton "Aceptar y Guardar Evaluaciones":
                xsize 380
                ysize 52
                xalign 0.5
                background Solid("#0284c7")
                hover_background Solid("#38bdf8")
                text_align (0.5, 0.5)
                text_size 16
                text_bold True
                text_color "#ffffff"
                action [
                    Function(telemetria.registrar_decision, f"Evaluación final sesión: Sentirse={eval_final_p1}, Claridad={eval_final_p2}, Comprension={eval_final_p3}, Aplicabilidad={eval_final_p4}", +1, +1, False),
                    Hide("escala_evaluacion_final"),
                    Return(True)
                ]

