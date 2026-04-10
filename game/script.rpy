# Coloca el código de tu juego en este archivo.

# Declara los personajes usados en el juego como en el ejemplo:

define a = Character("Arilia", color="#9370db")
default berrinche_count = 0
default amor_count = 0
default soledad_count = 5
default poder_count = 0
default creencia_count = 5 # Empieza en 5 para que pueda subir o bajar
default guasa_count = 0

# El juego comienza aquí.

label start:
    # Por ahora no tenemos imágenes, así que usaremos fondos de color plano
    scene bg Cementerio
    show arilia neutra 

    "El viento sopla con fuerza sobre el Cementerio de los Efímeros, agitando la hierba seca."
    "El eco de los martillazos de las forjas humanas llega desde el valle, constante... irritante."

    # Aquí es donde Arilia habla por primera vez
    a "Diez años, mamá. Y la Diosa Aina sigue con su eterno reloj de arena atascado."
    a "Supongo que estar muerta te da la paciencia que a mí me falta."
    menu:
        "Gritar al cielo con rabia":
            # Aquí sumamos un punto a una variable oculta si queremos
            $ berrinche_count += 1
            a "¡Eh, tú! ¡La de la gárgola de piedra! ¿Estás sorda o es que el tiempo corre distinto cuando eres eterna?"
            "Tu voz se pierde en el viento sin obtener respuesta. Solo el eco de las forjas te contesta."

        "Guardar un silencio amargo":
            a "..."
            "Cierras los ojos, apretando los dientes. El silencio de la Diosa es un peso físico sobre tus hombros."
            a "Algún día, Aina... Algún día me darás una explicación."

    "Te ajustas la capucha morada. El frío empieza a calar, pero el fuego que sientes por dentro es suficiente para mantenerte en pie."
    "Es hora de marcharse de aquí."
    return
