class sebastianmurcia:
    def __init__(self, cadena):
        self.cadena = cadena
    def eliminar_numeros(self):
        return "".join(c for c in self.cadena if not c.isdigit())
x = sebastianmurcia("Python1234")
print(x.eliminar_numeros())
