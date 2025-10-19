class SebastianMurcia:
    def __init__(self):
        self.contactos = {}

    def agregar_contacto(self, nombre, telefono):
        self.contactos[nombre] = telefono

    def buscar_contacto(self, nombre):
        if nombre in self.contactos:
            print(f"{nombre}: {self.contactos[nombre]}")
        else:
            print("Contacto no encontrado.")

    def eliminar_contacto(self, nombre):
        if nombre in self.contactos:
            del self.contactos[nombre]
            print("Contacto eliminado.")
        else:
            print("No existe ese contacto.")

    def mostrar_todos(self):
        for n, t in self.contactos.items():
            print(f"{n}: {t}")
agenda = SebastianMurcia()
agenda.agregar_contacto("Laura", "3214567890")
agenda.buscar_contacto("Laura")
agenda.mostrar_todos()
