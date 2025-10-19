class SebastianMurcia:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.prestado = False
        self.historial = [] 

    def prestar(self, quien):
        if self.prestado:
            raise ValueError("El libro ya está prestado")
        self.prestado = True
        self.historial.append(("prestado", quien))

    def devolver(self, quien):
        if not self.prestado:
            raise ValueError("El libro no está prestado")
        self.prestado = False
        self.historial.append(("devuelto", quien))

    def info(self):
        return {"titulo": self.titulo, "autor": self.autor, "prestado": self.prestado}

def demo():
    lib = SebastianMurcia("Cien Años de Soledad", "Gabriel García Márquez")
    print("Info:", lib.info())
    lib.prestar("María")
    print("Prestado?:", lib.info()["prestado"])
    lib.devolver("María")
    print("Historial:", lib.historial)

if __name__ == "__main__":
    demo()
