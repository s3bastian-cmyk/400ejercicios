class sebastianmurcia:
    def __init__(self, cadena):
        self.cadena = cadena
    def ultima_palabra(self):
        return self.cadena.split()[-1]
t = sebastianmurcia("Aprendiendo POO con Python")
print(t.ultima_palabra())
