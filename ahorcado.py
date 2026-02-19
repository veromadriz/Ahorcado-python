
import random

intentos = 5
letras_usadas = []
letras_incorrectas = []
guiones = []

palabras = ["Mariposa", "Desarrollo", "Lazo", "Gato", "Amigo"]

palabra_escondida = random.choice(palabras).lower()

for letra in palabra_escondida:
    guiones.append("_")

while intentos > 0 and "_" in guiones:
    print("\nPalabra:", " ".join(guiones))
    print("Te quedan:", intentos, "intentos")
    print("Letras incorrectas:", letras_incorrectas)

    letra = input("Ingresa una letra: ").lower()

    if len(letra) != 1 or not letra.isalpha():
        print("Ingresa sólo una letra!")
        continue

    if letra in letras_usadas:
        print("Ya usaste esta letra!!")
        continue

    letras_usadas.append(letra)

    if letra in palabra_escondida:
        print("¡Correcto!")
        for i in range(len(palabra_escondida)):
            if palabra_escondida[i] == letra:
                guiones[i] = letra
    else:
        print("Incorrecto :(")
        intentos -= 1
        letras_incorrectas.append(letra)

if "_" not in guiones:
    print("¨¡Felicidades! ¡Ganaste! La palabra era", palabra_escondida)
else:
    print("Perdiste UnU, la palabra era", palabra_escondida)
