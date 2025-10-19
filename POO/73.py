class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def invertir_palabras(self):
        return " ".join(self.texto.split()[::-1])
t = sebastianmurcia("Hola mundo desde Python")
print(t.invertir_palabras())
