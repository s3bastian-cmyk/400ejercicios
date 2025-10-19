class sebastianmurcia:
    def __init__(self, nombre, puntos):
        self.nombre = nombre
        self.puntos = puntos
    def nivel(self):
        if self.puntos < 50:
            return "Principiante"
        elif self.puntos < 100:
            return "Intermedio"
        else:
            return "Avanzado"
u = sebastianmurcia("Sebas", 120)
print(u.nivel())
