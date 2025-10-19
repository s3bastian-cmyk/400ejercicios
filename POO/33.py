class sebastianmurcia:
    def __init__(self, palabra, repeticiones):
        self.palabra = palabra
        self.repeticiones = repeticiones
    def repetir(self):
        return self.palabra * self.repeticiones
r = sebastianmurcia("Hola", 3)
print(r.repetir())
