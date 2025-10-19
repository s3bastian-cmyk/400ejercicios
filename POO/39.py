class sebastianmurcia:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def cumple(self):
        self.edad += 1
        return self.edad
p = sebastianmurcia("Ana", 29)
print(p.cumple())
