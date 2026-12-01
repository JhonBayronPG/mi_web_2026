import random

PALABRAS = ["PYTHON", "TECLADO", "PROGRAMA", "VARIABLE", "FUNCION", "BUCLE", "ARCHIVO", "PANTALLA"]

DIBUJOS = [
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]


def elegir_palabra():
    # Escoge una palabra al azar de la lista
    return random.choice(PALABRAS)


def mostrar_palabra(palabra_oculta):
    # Muestra la palabra con espacios entre cada letra: _ _ L _
    print(" ".join(palabra_oculta))


def pedir_letra(letras_usadas):
    # Pide una letra hasta que el usuario escriba una válida
    while True:
        letra = input("Ingresa una letra: ").upper()

        if len(letra) != 1:
            print("Debe ingresar solo 1 letra")
        elif letra < "A" or letra > "Z":
            print("Debe ingresar una letra entre A y Z")
        elif letra in letras_usadas:
            print("Ya ha utilizado la letra")
        else:
            return letra


def revelar_letra(palabra, palabra_oculta, letra):
    # Cambia cada "_" por la letra en las posiciones donde aparece
    for i in range(len(palabra)):
        if palabra[i] == letra:
            palabra_oculta[i] = letra


def jugar():
    palabra = elegir_palabra()
    palabra_oculta = ["_"] * len(palabra)
    letras_usadas = []
    vidas = 6

    print("=== JUEGO DEL AHORCADO ===")

    while vidas > 0 and "_" in palabra_oculta:
        print()
        mostrar_palabra(palabra_oculta)
        letra = pedir_letra(letras_usadas)
        letras_usadas.append(letra)

        if letra in palabra:
            revelar_letra(palabra, palabra_oculta, letra)
            print("¡Bien! Esa letra sí está.")
        else:
            vidas = vidas - 1
            print("Esa letra no está.")
            print("Vidas:", vidas)
            errores = 6 - vidas
            print(DIBUJOS[errores - 1])

    if vidas == 0:
        print("Perdiste. La palabra era:", palabra)
    else:
        mostrar_palabra(palabra_oculta)
        print("¡Ganaste!")


def main():
    jugar_de_nuevo = True

    while jugar_de_nuevo:
        jugar()

        respuesta = ""
        while respuesta != "J" and respuesta != "F":
            respuesta = input("¿Quieres (J) jugar de nuevo o (F) finalizar? ").upper()

        if respuesta == "F":
            jugar_de_nuevo = False

    print("Gracias por jugar")


main()