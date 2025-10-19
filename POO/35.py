class sebastianmurcia:
    def __init__(self, velocidad, tiempo):
        self.velocidad = velocidad
        self.tiempo = tiempo
    def distancia(self):
        return self.velocidad * self.tiempo
m = sebastianmurcia(50, 2)
print(m.distancia())
