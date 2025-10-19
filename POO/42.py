class sebastianmurcia:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area_rectangulo(self):
        return self.base * self.altura
r = sebastianmurcia(5, 7)
print(r.area_rectangulo())
