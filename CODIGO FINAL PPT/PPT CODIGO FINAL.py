#  IMPORTAR LIBRERÍAS
import random

import time
time.sleep(1)

# CONFIGURACIÓN DEL JUEGO

opciones = ("piedra", "papel", "tijera")

#INICIO DEL JUEGO

print("==============================")
print("....PIEDRA....PAPEL..O..TIJERA")
print("==============================")
print("==============================")
print("==============================")
print("==============================")
print("==============================")

time.sleep(1)

#ELECCIÓN DEL JUGADOR

continuar="1"
while continuar=="1":
    jugador=input("ESCOJE:PIEDRA,PAPEL O TIJERAS: ").lower().strip()
    computadora = random.choice(opciones)
    print(f"La computadora eligió: {computadora}")
    time.sleep(1)
    print("ANALIZANDO RESULTADOS? ......")
    time.sleep(1)
    if jugador not in opciones:
        print("Opción no válida. Intenta con piedra, papel o tijera.")
        continue
    elif jugador == computadora:
        print("EMPATE")
    
    elif ((jugador == "piedra" and computadora=="tijera") or (jugador== "papel" and computadora == "piedra") or (jugador == "tijera" and computadora == "papel")):
        print("GANASTE")
    # MOSTRAR PUNTUACIÓN
    else:
        print("PERDISTE")
    time.sleep(1)
    print("¿Deseas jugar otra vez?")
    time.sleep(1)
    print("1=SI")
    print("2=NO")
    time.sleep(1)
    
    continuar=input("DESEA CONTINUAR: ")
    
    if continuar == "1":
        print("CARGANDO.")
        time.sleep(1)
        print("CARGANDO..")
        time.sleep(1)
        print("CARGANDO...")
        time.sleep(1)
print ("GRACIAS POR JUGAR")
