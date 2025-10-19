class sebastianmurcia:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def descripcion(self):
        return f"{self.nombre} tiene {self.edad} años"
p = sebastianmurcia("Sebastian", 25)
print(p.descripcion())

