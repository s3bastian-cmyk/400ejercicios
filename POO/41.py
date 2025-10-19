class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def contar_consonantes(self):
        return sum(1 for c in self.palabra.lower() if c in "bcdfghjklmnñpqrstvwxyz")
p = sebastianmurcia("Sebastian")
print(p.contar_consonantes())
