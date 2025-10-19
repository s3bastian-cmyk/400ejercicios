class sebastianmurcia:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"
p = sebastianmurcia("Sebastian", "Murcia")
print(p.nombre_completo())

