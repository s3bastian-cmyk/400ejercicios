class sebastianmurcia:
    def __init__(self, cadena):
        self.cadena = cadena
    def quitar_puntuacion(self):
        return "".join(c for c in self.cadena if c.isalnum() or c.isspace())
t = sebastianmurcia("Hola, mundo! Python es genial.")
print(t.quitar_puntuacion())