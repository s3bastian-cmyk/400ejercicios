class sebastianmurcia:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
    def aprobado(self):
        return self.nota >= 3
e = sebastianmurcia("Pedro", 4)
print(e.aprobado())