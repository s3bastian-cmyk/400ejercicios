class sebastianmurcia:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
    def perimetro(self):
        return 2 * (self.ancho + self.alto)
r = sebastianmurcia(4, 6)
print(r.perimetro())
