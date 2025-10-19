class sebastianmurcia:
    def __init__(self, nombre):
        self.nombre = nombre
    def iniciales(self):
        partes = self.nombre.split()
        return "".join(p[0].upper() for p in partes)
i = sebastianmurcia("sebastian murcia")
print(i.iniciales())
