class SebastianMurcia:
    def __init__(self, titular, saldo_inicial=0.0):
        self.titular = titular
        self.saldo = float(saldo_inicial)
        self.historial = [] 

    def depositar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("Cantidad debe ser positiva")
        self.saldo += cantidad
        self.historial.append(("deposito", cantidad, self.saldo))

    def retirar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("Cantidad debe ser positiva")
        if cantidad > self.saldo:
            raise ValueError("Fondos insuficientes")
        self.saldo -= cantidad
        self.historial.append(("retiro", cantidad, self.saldo))

    def mostrar_saldo(self):
        return self.saldo

    def obtener_historial(self, n=None):
        return self.historial if n is None else self.historial[-n:]

def demo():
    c = SebastianMurcia("Sebastián", 100.0)
    c.depositar(50)
    try:
        c.retirar(200)
    except ValueError as e:
        print("Error:", e)
    c.retirar(30)
    print("Saldo final:", c.mostrar_saldo())
    print("Historial:", c.obtener_historial())

if __name__ == "__main__":
    demo()

