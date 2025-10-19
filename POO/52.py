class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def minusculas(self):
        return self.palabra.lower()
p = sebastianmurcia("MURCIA")
print(p.minusculas())