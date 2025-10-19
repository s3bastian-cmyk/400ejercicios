class sebastianmurcia:
    def __init__(self, cadena):
        self.cadena = cadena
    def contar_palabra(self, palabra):
        return self.cadena.lower().split().count(palabra.lower())
c = sebastianmurcia("hola mundo hola python")
print(c.contar_palabra("hola"))
