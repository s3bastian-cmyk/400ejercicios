class sebastianmurcia:
    def __init__(self, nombre, carrera):
        self.nombre = nombre
        self.carrera = carrera
    def presentar(self):
        print(f"Soy {self.nombre} y estudio {self.carrera}.")
e = sebastianmurcia("Sebastian", "Ingeniería")
e.presentar()