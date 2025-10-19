class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def sin_vocales(self):
        return "".join(c for c in self.palabra if c.lower() not in "aeiou")
p = sebastianmurcia("murcia")
print(p.sin_vocales())
