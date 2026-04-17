import random
import json

class AgenteQLearning:
    def __init__(self, epsilon=0.1, alpha=0.1, gamma=0.9):
        self.q = {}
        self.epsilon = epsilon
        self.alpha = alpha
        self.gamma = gamma

    def obtener_estado(self, tablero):
        return str(tablero)

    def elegir_accion(self, estado, acciones):
        if random.random() < self.epsilon:
            return random.choice(acciones)
        else:
            valores = []
            for a in acciones:
                clave = f"{estado}|{a}"
                valores.append(self.q.get(clave, 0))
                max_valor = max(valores)
                mejores = [a for a, v in zip(acciones, valores) if v == max_valor]
            return random.choice(mejores)

    def actualizar(self, estado, accion, recompensa, siguiente_estado, acciones):
        clave = f"{estado}|{accion}"

        valores_siguientes = []
        for a in acciones:
            clave_sig = f"{siguiente_estado}|{a}"
            valores_siguientes.append(self.q.get(clave_sig, 0))

        max_q = max(valores_siguientes) if valores_siguientes else 0
        actual = self.q.get(clave, 0)

        self.q[clave] = actual + self.alpha * (
            recompensa + self.gamma * max_q - actual
        )

    def guardar(self, archivo="qtable.json"):
        with open(archivo, "w") as f:
            json.dump(self.q, f)

    def cargar(self, archivo="qtable.json"):
        try:
            with open(archivo, "r") as f:
                self.q = json.load(f)
        except:
            self.q = {}