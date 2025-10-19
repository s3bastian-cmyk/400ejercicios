class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def invertir(self):
        return self.palabra[::-1]
inv = sebastianmurcia("python")
print(inv.invertir())


# 20
class sebastianmurcia:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
    def aprobado(self):
        return self.nota >= 3
e = sebastianmurcia("Pedro", 4)
print(e.aprobado())

