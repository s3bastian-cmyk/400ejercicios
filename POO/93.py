class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def contiene_palabra(self, palabra):
        return palabra.lower() in self.texto.lower()
t = sebastianmurcia("Python es genial")
print(t.contiene_palabra("python"))
