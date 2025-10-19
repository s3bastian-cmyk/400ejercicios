class sebastianmurcia:
    def __init__(self, nombre, ciudad):
        self.nombre = nombre
        self.ciudad = ciudad
    def presentacion(self):
        print(f"Hola, soy {self.nombre} y vivo en {self.ciudad}.")
p = sebastianmurcia("Sebastian", "Bogotá")
p.presentacion()
