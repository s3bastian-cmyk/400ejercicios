class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def contar_vocales(self):
        return sum(1 for c in self.palabra.lower() if c in "aeiou")
p = sebastianmurcia("murcia")
print(p.contar_vocales())
