import random

preguntasJuego = {
    1: [
        {
            "pregunta": "¿De que color es el cielo en un dia despejado?",
            "opciones": ["A.Verde", "B.Azul", "C.Rojo", "D.Naranja"],
            "respuesta": "B",
        },
        {
            "pregunta": "¿Cuántas patas tiene un perro",
            "opciones": ["A.Dos", "B.Seis", "C.Cuatro", "D.Ocho"],
            "respuesta": "C",
        },
    ],
    2: [
        {
            "pregunta": "¿Cuál es la capital de España?",
            "opciones": ["A.Madrid", "B.Barcelona", "C.Sevilla", "D.Valencia"],
            "respuesta": "A",
        },
        {
            "pregunta": "¿Qué planeta es conocido como el (planeta rojo)?",
            "opciones": ["A.Marte", "B.Venus", "C.Saturno", "D.Júpiter"],
            "respuesta": "A",
        },
    ],
    3: [
        {
            "pregunta": "¿Quién escribió Cien años de soledad?",
            "opciones": [
                "A.Mario Vargas Llosa",
                "B.Gabriel García Márquez",
                "C.Isabel Allende",
                "D.Pablo Neruda",
            ],
            "respuesta": "B",
        },
        {
            "pregunta": "¿Cuántos continentes hay en la Tierra?",
            "opciones": ["A.5", "B.6", "C.7", "D.8"],
            "respuesta": "C",
        },
    ],
    4: [
        {
            "pregunta": "¿Qué gas es esencial para que podamos respirar?",
            "opciones": [
                "A.Oxígeno",
                "B.Nitrógeno",
                "C.Hidrógeno",
                "D.Dióxido de carbono",
            ],
            "respuesta": "A",
        },
        {
            "pregunta": "¿Cuál es el número primo más bajo?",
            "opciones": ["A.0", "B.1", "C.2", "D.3"],
            "respuesta": "C",
        },
    ],
    5: [
        {
            "pregunta": "¿En qué año llegó el hombre a la Luna?",
            "opciones": ["A.1965", "B.1969", "C.1971", "D.1973"],
            "respuesta": "B",
        },
        {
            "pregunta": "¿Qué país tiene forma de bota?",
            "opciones": ["A.Grecia", "B.Italia", "C.Turquía", "D.Francia"],
            "respuesta": "B",
        },
    ],
    6: [
        {
            "pregunta": "¿Qué elemento químico tiene el símbolo (Au)?",
            "opciones": ["A.Plata", "B.Aluminio", "C.Oro", "D.Uranio"],
            "respuesta": "C",
        },
        {
            "pregunta": "¿Quién pintó “La noche estrellada”?",
            "opciones": ["A.Monet", "B.Picasso", "C.Van Gogh", "D.Da Vinci"],
            "respuesta": "C",
        },
    ],
    7: [
        {
            "pregunta": "¿Cuál es la capital de Nueva Zelanda?",
            "opciones": [
                "A.Auckland",
                "B.Wellington",
                "C.Christchurch",
                "D.Dunedin",
            ],
            "respuesta": "B",
        },
        {
            "pregunta": "¿Cuál es la raíz cuadrada de 144?",
            "opciones": ["A.10", "B.11", "C.12", "D.14"],
            "respuesta": "C",
        },
    ],
    8: [
        {
            "pregunta": "¿Qué filósofo dijo “Solo sé que no sé nada”?",
            "opciones": [
                "A.Platón",
                "B.Sócrates",
                "C.Aristóteles",
                "D.Pitágoras",
            ],
            "respuesta": "B",
        },
        {
            "pregunta": "¿En qué año comenzó la Primera Guerra Mundial?",
            "opciones": ["A.1912", "B.1914", "C.1916", "D.1918"],
            "respuesta": "B",
        },
    ],
    9: [
        {
            "pregunta": (
                "¿Qué científico propuso la teoría del electromagnetismo"
                " unificado?"
            ),
            "opciones": [
                "A.Isaac Newton",
                "B.James Clerk Maxwell",
                "C.Nikola Tesla",
                "D.Albert Einstein",
            ],
            "respuesta": "B",
        },
        {
            "pregunta": (
                "¿Cuál es el país con más lenguas oficiales reconocidas?"
            ),
            "opciones": ["A.Suiza", "B.Sudáfrica", "C.India", "D.Canadá"],
            "respuesta": "B",
        },
    ],
    10: [
        {
            "pregunta": (
                "¿Cuál es el nombre del satélite natural más grande de Saturno?"
            ),
            "opciones": ["A.Europa", "B.Titán", "C.Ganimedes", "D.Encélado"],
            "respuesta": "B",
        },
        {
            "pregunta": (
                "¿Qué obra musical fue compuesta por Stravinski y causó"
                " disturbios en su estreno en 1913?"
            ),
            "opciones": [
                "A.El lago de los cisnes",
                "B.La consagración de la primavera",
                "C.Carmen",
                "D.Rapsodia en azul",
            ],
            "respuesta": "B",
        },
    ],
}

# Tupla de premios por nivel
tablaPremios = (
    1000,
    2000,
    5000,
    10000,
    20000,
    50000,
    100000,
    250000,
    500000,
    1000000,
)

# Variables en camelCase
acumuladorDinero = 0
valorGanado = 0
ayudaAmigoDisponible = True
ayudaCincuentaDisponible = True
ayudaPublicoDisponible = True
cambioPreguntaDisponible = True
juegoEnCurso = True

for nivelActual in range(1, 11):
  if juegoEnCurso == False:
    break

  # 0 es pregunta principal, 1 es pregunta de cambio
  indicePregunta = 0
  datosPregunta = preguntasJuego[nivelActual][indicePregunta]

  listaOpciones = []
  for textoOpcion in datosPregunta["opciones"]:
    listaOpciones.append(textoOpcion)

  preguntaResuelta = False

  while preguntaResuelta == False and juegoEnCurso == True:
    print("\n------------------------------------------")
    print("Nivel:", nivelActual, "de 10")
    print("Premio del nivel:", tablaPremios[nivelActual - 1])
    print("Acumulador de dinero:", acumuladorDinero)
    print("------------------------------------------")
    print(datosPregunta["pregunta"])
    print("")

    for opcionActual in listaOpciones:
      print(opcionActual)

    print("")
    print("Responder: A, B, C o D")
    print("Retirarse: R")
    print("Cambiar pregunta: C")
    print("Ayuda 1: Llamar amigo")
    print("Ayuda 2: 50/50")
    print("Ayuda 3: Pregunta publico")

    opcionUsuario = input("\nEscribe tu opcion: ")
    opcionUsuario = opcionUsuario.strip()
    opcionUsuario = opcionUsuario.upper()

    if opcionUsuario == "R":
      valorGanado = acumuladorDinero
      juegoEnCurso = False
      print("Te retiraste del juego.")
      print("Valor ganado:", valorGanado)

    elif opcionUsuario == "C":
      if cambioPreguntaDisponible == True and indicePregunta == 0:
        indicePregunta = 1
        datosPregunta = preguntasJuego[nivelActual][indicePregunta]
        listaOpciones = []
        for textoOpcion in datosPregunta["opciones"]:
          listaOpciones.append(textoOpcion)
        cambioPreguntaDisponible = False
        print("Se realizo el cambio de pregunta.")
      else:
        print("Ya no puedes cambiar de pregunta.")

    elif opcionUsuario == "1":
      if ayudaAmigoDisponible == True:
        ayudaAmigoDisponible = False
        letrasAmigo = ["A", "B", "C", "D"]
        posicionAleatoria = random.randrange(0, 4)
        sugerenciaAmigo = letrasAmigo[posicionAleatoria]
        print("Llamando a un amigo...")
        print("Tu amigo dice que puede ser:", sugerenciaAmigo)
      else:
        print("Ya utilizaste llamar a un amigo.")

    elif opcionUsuario == "2":
      if ayudaCincuentaDisponible == True:
        ayudaCincuentaDisponible = False
        respuestaCorrecta = datosPregunta["respuesta"]
        otrasOpciones = []
        for letraCandidata in ["A", "B", "C", "D"]:
          if letraCandidata != respuestaCorrecta:
            otrasOpciones.append(letraCandidata)

        indiceExtra = random.randrange(0, 3)
        opcionExtra = otrasOpciones[indiceExtra]

        opcionesReducidas = []
        for opcionCompleta in datosPregunta["opciones"]:
          letraInicial = opcionCompleta[0].upper()
          if letraInicial == respuestaCorrecta or letraInicial == opcionExtra:
            opcionesReducidas.append(opcionCompleta)

        listaOpciones = opcionesReducidas
        print("Se aplico la ayuda 50/50.")
      else:
        print("Ya utilizaste la ayuda 50/50.")

    elif opcionUsuario == "3":
      if ayudaPublicoDisponible == True:
        ayudaPublicoDisponible = False
        votoA = random.randrange(1, 101)
        votoB = random.randrange(1, 101)
        votoC = random.randrange(1, 101)
        votoD = random.randrange(1, 101)
        print("Votos del publico:")
        print("A:", votoA, "%")
        print("B:", votoB, "%")
        print("C:", votoC, "%")
        print("D:", votoD, "%")
      else:
        print("Ya utilizaste la ayuda de pregunta al publico.")

    elif (
        opcionUsuario == "A"
        or opcionUsuario == "B"
        or opcionUsuario == "C"
        or opcionUsuario == "D"
    ):
      opcionVisible = False
      for opcionCompleta in listaOpciones:
        if opcionCompleta[0].upper() == opcionUsuario:
          opcionVisible = True

      if opcionVisible == False:
        print("Esa opcion no esta disponible.")
      else:
        preguntaResuelta = True
        if opcionUsuario == datosPregunta["respuesta"]:
          acumuladorDinero = tablaPremios[nivelActual - 1]
          valorGanado = acumuladorDinero
          print("¡Respuesta correcta!")
          print("Acumulador de dinero:", acumuladorDinero)
        else:
          valorGanado = 0
          juegoEnCurso = False
          print("Respuesta incorrecta.")
          print("La respuesta correcta era:", datosPregunta["respuesta"])
          print("Valor ganado:", valorGanado)

    else:
      print("Opcion no valida.")

print("\n------------------------------------------")
print("Fin del juego")
print("Acumulador de dinero:", acumuladorDinero)
print("Valor ganado:", valorGanado)
print("------------------------------------------")