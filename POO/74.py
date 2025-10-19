class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def contiene_vocal(self):
        return any(c in "aeiouAEIOU" for c in self.palabra)
p = sebastianmurcia("xyz")
print(p.contiene_vocal())
