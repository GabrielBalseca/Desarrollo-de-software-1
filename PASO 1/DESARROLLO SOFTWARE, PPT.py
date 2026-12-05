opciones=("piedra","papel","tijera") 
print("....PIEDRA....PAPEL..O..TIJERA")

jugador=input("Escoje:PIEDRA,PAPEL O TIJERAS: ").lower

print("QUIEN GANARA? ......")

import time
time.sleep(10)

import random
computadora= random.choice(opciones)

if jugador == computadora:
    print("EMPATE")
elif jugador=="piedra" and computadora=="tijera" or jugador== "papel" and computadora=="piedra" or jugador=="tijera" and computadora=="papel":
    print("GANASTE")
else:
    print("PERDISTE")