class SebastianMurcia:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, nota):
        if nota < 0 or nota > 100:
            raise ValueError("Nota inválida")
        self.notas.append(float(nota))

    def promedio(self):
        if not self.notas:
            return 0.0
        return sum(self.notas) / len(self.notas)

    def aprobado(self, umbral=60):
        return self.promedio() >= umbral

def demo():
    e = SebastianMurcia("Luis")
    for n in [75, 82, 90, 58]:
        e.agregar_nota(n)
    print("Promedio:", e.promedio())
    print("Aprobado:", e.aprobado(60))

if __name__ == "__main__":
    demo()
