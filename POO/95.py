class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def invertir_cadena(self):
        return self.texto[::-1]
t = sebastianmurcia("Python")
print(t.invertir_cadena())
