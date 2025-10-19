class sebastianmurcia:
    def __init__(self, lado):
        self.lado = lado
    def volumen_cubo(self):
        return self.lado ** 3
c = sebastianmurcia(4)
print(c.volumen_cubo())
