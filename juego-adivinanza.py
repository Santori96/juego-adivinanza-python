import random

numero_secreto = random.randint(0, 101)
cant_intentos = 0
cant_max = 5
adivinado = False

print("¡Bienvenido al juego de adivinar el numero secreto!")

while not adivinado and cant_intentos <= cant_max:
    entrada = input("Introduce un numero del 0 al 100 ")
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicitaciones has adivinado el numero secreto! ")
        adivinado = True
    elif numero < numero_secreto:
        print("El numero es mayor al ingresado ")
    else:
        print("El numero es menor al ingresado ")

    cant_intentos += 1

if not cant_intentos < cant_max:
    print("¡Game Over! No has podido adivinar, se te acabaron los intentos")
    print("El numero era : ", numero_secreto)
