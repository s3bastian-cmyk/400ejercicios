class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def letras_unicas(self):
        return set(self.palabra)
p = sebastianmurcia("murcia")
print(p.letras_unicas())

