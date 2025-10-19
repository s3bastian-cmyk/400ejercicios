class sebastianmurcia:
    def __init__(self, cadena):
        self.cadena = cadena
    def primera_palabra(self):
        return self.cadena.split()[0]
t = sebastianmurcia("Hola mundo desde Python")
print(t.primera_palabra())