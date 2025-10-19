class sebastianmurcia:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area_triangulo(self):
        return (self.base * self.altura) / 2
t = sebastianmurcia(6, 8)
print(t.area_triangulo())
