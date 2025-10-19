class SebastianMurcia:
    def __init__(self):
        self.contactos = {} 
    def agregar(self, nombre, telefono, email=None):
        if nombre in self.contactos:
            raise ValueError("Contacto ya existe.")
        self.contactos[nombre] = {"telefono": telefono, "email": email}
    def buscar(self, nombre):
        return self.contactos.get(nombre)
    def eliminar(self, nombre):
        return self.contactos.pop(nombre, None)
    def listar(self):
        return [(n, v["telefono"], v["email"]) for n, v in self.contactos.items()]
def demo():
    a = SebastianMurcia()
    a.agregar("Laura", "3123456789", "laura@example.com")
    a.agregar("Sebastián", "3001112222")
    print("Lista:", a.listar())
    print("Buscar Laura:", a.buscar("Laura"))
    a.eliminar("Sebastián")
    print("Después de eliminar:", a.listar())
if __name__ == "__main__":
    demo()