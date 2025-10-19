class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def contar_letras(self):
        return {c: self.palabra.count(c) for c in set(self.palabra)}
p = sebastianmurcia("murcia")
print(p.contar_letras())
