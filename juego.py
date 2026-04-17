import numpy as np

FILAS = 6
COLUMNAS = 7

def crear_tablero():
    return np.zeros((FILAS, COLUMNAS))

def colocar_ficha(tablero, columna, jugador):
    for fila in range(FILAS-1, -1, -1):
        if tablero[fila][columna] == 0:
            tablero[fila][columna] = jugador
            return True
    return False

def movimientos_validos(tablero):
    return [c for c in range(COLUMNAS) if tablero[0][c] == 0]

def verificar_ganador(tablero, jugador):
    # Horizontal
    for f in range(FILAS):
        for c in range(COLUMNAS - 3):
            if (tablero[f][c] == jugador and
                tablero[f][c+1] == jugador and
                tablero[f][c+2] == jugador and
                tablero[f][c+3] == jugador):
                return True

    # Vertical
    for f in range(FILAS - 3):
        for c in range(COLUMNAS):
            if (tablero[f][c] == jugador and
                tablero[f+1][c] == jugador and
                tablero[f+2][c] == jugador and
                tablero[f+3][c] == jugador):
                return True

    # Diagonal \
    for f in range(FILAS - 3):
        for c in range(COLUMNAS - 3):
            if (tablero[f][c] == jugador and
                tablero[f+1][c+1] == jugador and
                tablero[f+2][c+2] == jugador and
                tablero[f+3][c+3] == jugador):
                return True

    # Diagonal /
    for f in range(3, FILAS):
        for c in range(COLUMNAS - 3):
            if (tablero[f][c] == jugador and
                tablero[f-1][c+1] == jugador and
                tablero[f-2][c+2] == jugador and
                tablero[f-3][c+3] == jugador):
                return True

    return False
            
def mostrar_tablero(tablero):
    print("\nTablero:")
    for fila in tablero:
        print("|", end="")
        for celda in fila:
            if celda == 0:
                print(" . ", end="")
            elif celda == 1:
                print(" X ", end="")
            else:
                print(" O ", end="")
        print("|")
    print("  0  1  2  3  4  5  6\n")

    return False