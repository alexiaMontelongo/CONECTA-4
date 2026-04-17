from juego import *
from agente import *

def entrenar(episodios=1000, epsilon=0.1):
    agente = AgenteQLearning(epsilon=epsilon)
    victorias = 0

    for _ in range(episodios):
        tablero = crear_tablero()
        estado = agente.obtener_estado(tablero)

        terminado = False

        while not terminado:
            acciones = movimientos_validos(tablero)
            accion = agente.elegir_accion(estado, acciones)

            colocar_ficha(tablero, accion, 1)

            if verificar_ganador(tablero, 1):
                agente.actualizar(estado, accion, 1, estado, acciones)
                victorias += 1
                break

            nuevo_estado = agente.obtener_estado(tablero)
            agente.actualizar(estado, accion, 0, nuevo_estado, acciones)

            estado = nuevo_estado

    agente.guardar()
    return victorias

def jugar():
    agente = AgenteQLearning(epsilon=0)
    agente.cargar()

    tablero = crear_tablero()

    print("Eres O, la IA es X")
    print("Elige una columna del 1 al 7")

    while True:
        mostrar_tablero(tablero)
        col = int(input("Tu turno (0-6): "))
        colocar_ficha(tablero, col, 2)

        if verificar_ganador(tablero, 2):
            print("Ganaste!")
            break

        estado = agente.obtener_estado(tablero)
        acciones = movimientos_validos(tablero)
        accion = agente.elegir_accion(estado, acciones)

        colocar_ficha(tablero, accion, 1)

        if verificar_ganador(tablero, 1):
            print("La IA gana!")
            break

if __name__ == "__main__":
    episodios_lista = [10, 1000, 10000]
    epsilons = [0.01, 0.1, 0.2, 0.5, 0.8, 1]

    for e in epsilons:
        print(f"\n=== Epsilon: {e} ===")
        for ep in episodios_lista:
            victorias = entrenar(ep, e)
            print(f"Entrenamiento: {ep} juegos | Victorias IA: {victorias}")

    print("\nEntrenamiento terminado\n")

print("\nEstados con mayor valor en Q-table:")

agente = AgenteQLearning()
agente.cargar()

top = sorted(agente.q.items(), key=lambda x: x[1], reverse=True)[:5]

for estado, valor in top:
    print(f"Valor: {valor}")
    jugar()