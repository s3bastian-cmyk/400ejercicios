class SebastianMurcia:
    def __init__(self):
        self.libros = {}

    def agregar_libro(self, titulo, autor):
        self.libros[titulo] = {"autor": autor, "prestado": False}

    def prestar_libro(self, titulo):
        if titulo in self.libros and not self.libros[titulo]["prestado"]:
            self.libros[titulo]["prestado"] = True
            print(f"Libro '{titulo}' prestado con éxito.")
        else:
            print("No se puede prestar ese libro.")

    def devolver_libro(self, titulo):
        if titulo in self.libros and self.libros[titulo]["prestado"]:
            self.libros[titulo]["prestado"] = False
            print(f"Libro '{titulo}' devuelto correctamente.")
        else:
            print("Ese libro no estaba prestado.")

    def mostrar_libros(self):
        for t, d in self.libros.items():
            estado = "Prestado" if d["prestado"] else "Disponible"
            print(f"{t} - {d['autor']} - {estado}")
biblio = SebastianMurcia()
biblio.agregar_libro("El Principito", "Antoine de Saint-Exupéry")
biblio.prestar_libro("El Principito")
biblio.mostrar_libros()
