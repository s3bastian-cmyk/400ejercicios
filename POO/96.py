class sebastianmurcia:
    def __init__(self, nombre):
        self.nombre = nombre
    def saludo_formal(self):
        return f"Estimado {self.nombre}, un placer saludarle."
p = sebastianmurcia("Sebastian")
print(p.saludo_formal())
