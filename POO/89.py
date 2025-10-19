class sebastianmurcia:
    def __init__(self, grados):
        self.grados = grados
    def a_kelvin(self):
        return self.grados + 273.15
g = sebastianmurcia(25)
print(g.a_kelvin())
