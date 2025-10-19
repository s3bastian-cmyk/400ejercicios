class sebastianmurcia:
    def __init__(self, nombre):
        self.nombre = nombre
    def saludo(self):
        return f"Hola {self.nombre}, bienvenido!"
m = sebastianmurcia("Laura")
print(m.saludo())
