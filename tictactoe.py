from random import randrange
import time
import os


menu = "Escribe 1 para 1 Jugador\nEscribe 2 para 2 Jugadores\nEscribe 3 para salir\nSeleccione modo de juego: "

def limpiar_consola():
    os.system('cls' if os.name == 'nt' else 'clear')

def imprimir_tablero(tablero):
    print("+-----" * 3 + "+")
    for renglon in tablero:
        print("|     " * 3 + "|")
        for casilla in renglon:
            print("|  " + str(casilla) + "  ", end="")
        print("|")
        print("|     " * 3 + "|")
        print("+-----" * 3 + "+")

def turno_jugador(tablero, signo):
    while True:
        try:
            casilla = int(input("Ingresa una casilla: "))
            if not (casilla>0 and casilla<10):
                print("Ingresa una casilla que sea valida")
            else:
                casilla -=1
                ren = casilla // 3
                col = casilla % 3
                if tablero[ren][col] not in ['O','X']:
                    tablero[ren][col] = signo
                    break
                else:
                    print("Casilla ocupada, ingresa otra casilla")
        except ValueError:
            print("Ingresa un valor valido")
        except:
            print("ERROR: Algo salio mal")
        

def hacer_lista_de_casillas_libres(tablero):
    casillas_libres = []
    for renglon in range(3):
        for columna in range(3):
            if tablero[renglon][columna] not in ['O','X']:
                casillas_libres.append((renglon,columna))
    return casillas_libres

def victoria_para(tablero, signo):
    if signo == 'X':
        ganador = jugador2
    else:
        ganador = jugador1
    diagonal1 = diagonal2 = True
    for rc in range(3):
        if tablero[rc][0] == signo and tablero[rc][1] == signo and tablero[rc][2] == signo:
            return ganador
        if tablero[0][rc] == signo and tablero[1][rc] == signo and tablero[2][rc] == signo:
            return ganador
    if tablero[1][1] == signo:
        if tablero[0][0] == signo and tablero[2][2] == signo:
            return ganador
        elif tablero[2][0] == signo and tablero[0][2] == signo:
            return ganador
    return None

def turno_computadora(tablero):
    casillas_libres = hacer_lista_de_casillas_libres(tablero)
    cantidad = len(casillas_libres)
    if cantidad > 0:
        elegida = randrange(cantidad)
        ren, col = casillas_libres[elegida]
        tablero[ren][col] = 'X'

def mostrar_reglas():
    print("REGLAS\n" +
          "1. Se utiliza un tablero con 9 espacios, dispuestos en una cuadricula de 3x3.\n" +
          "2. Cada jugador elige un simbolo para representar sus movimientos (\"O\",\"X\").\n" +
          "3. Los jugadores se turnan para marcar un espacio vacio en el tablero.\n" +
          "4. El objetivo es ser el primer jugador en consehuir que sus tres marcas esten alineadas en una fila horizontal, vertical o diagonal.\n" +
          "5. El juego termina cuando uno de los dos jugadores logra alinear tres marcas o cuando todas las casillas del tablero esten ocupadas sin que haya un gandor.")
    
#Inicia el juego
while True:
    mostrar_reglas()
    try:
        modo_juego = int(input(menu))
        limpiar_consola()
        tablero = [[1,2,3],[4,5,6],[7,8,9]]
    except ValueError:
        print("Ingrese un valor valido.")
    except:
        print("ERROR: Algo salio mal.")
    if modo_juego == 1:
        #Modo jugador vs PC
        jugador2 = 'PC'
        jugador1 = input("Escribe tu nombre: ")
        limpiar_consola()
        imprimir_tablero(tablero)
        while True:
            print("Turno de", jugador1)
            turno_jugador(tablero, 'O')
            limpiar_consola()
            imprimir_tablero(tablero)
            ganador = victoria_para(tablero, 'O')
            if ganador != None:
                break
            libres = hacer_lista_de_casillas_libres(tablero)
            if len(libres) == 0:
                ganador = ""
                break
            print("Turno de", jugador2)
            time.sleep(3)
            turno_computadora(tablero)
            limpiar_consola()
            imprimir_tablero(tablero)
            ganador = victoria_para(tablero, 'X')
            if ganador != None:
                break
    elif modo_juego == 2:
        #Modo jugador vs jugador
        jugador1 = input("Escribe tu nombre Jugador 1: ")
        jugador2 = input("Escribe tu nombre Jugador 2: ")
        limpiar_consola()
        imprimir_tablero(tablero)
        while True:
            print("Turno de", jugador1)
            turno_jugador(tablero, 'O')
            limpiar_consola()
            imprimir_tablero(tablero)
            ganador = victoria_para(tablero, 'O')
            if ganador != None:
                break
            libres = hacer_lista_de_casillas_libres(tablero)
            if len(libres) == 0:
                ganador = ""
                break
            print("Turno de", jugador2)
            turno_jugador(tablero, 'X')
            limpiar_consola()
            imprimir_tablero(tablero)
            ganador = victoria_para(tablero, 'X')
            if ganador != None:
                break
    elif modo_juego == 3:
        #Salir del juego
        break
    else:
        print("Elige un modo de juego valido!")
    #Determinar Ganador
    if modo_juego in [1,2]:
        if ganador != "":
            print("El ganador es", ganador)
        else:
            print("Empate")
        time.sleep(3)
    limpiar_consola()
