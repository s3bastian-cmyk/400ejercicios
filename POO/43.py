class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def contiene_numero(self):
        return any(c.isdigit() for c in self.palabra)
p = sebastianmurcia("abc123")
print(p.contiene_numero())
