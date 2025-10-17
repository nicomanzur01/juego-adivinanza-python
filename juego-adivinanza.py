

import random


numero_secreto = random.randint(1,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el número secreto")

while not adivinado and cant_intentos < cant_max_intentos:
    numero = int(input("Introduce un número del 1 al 99: "))
    #IMPORTANTE: Convertir a número, ya que así no funciona porque input trae un texto, entonces hay que castear
    #El casteo es lo que hicimos de antes de poner el input metimos "int" entonces eso lo convierte en un int
    #Otra manera de castear podria haber sido de la siguiente manera:
        #entrada = input("Introduce un número del 1 al 99: ")
        #numero = int(entrada)
    #Este último es más largo y engorroso de definir, por ahí es más fácil como se ve en la ejecución del código


    if numero == numero_secreto:
        print("Felicidades has adivinado el número secreto")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
    
    cant_intentos += 1

if not cant_intentos < cant_max_intentos: 
    print("Game Over! No has podido adivinar el número dentro de los 5 intentos")
