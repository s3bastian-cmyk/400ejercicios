class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def primera_letra(self):
        return self.palabra[0]
p = sebastianmurcia("python")
print(p.primera_letra())
