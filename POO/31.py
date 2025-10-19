class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def sin_espacios(self):
        return self.texto.replace(" ", "")
t = sebastianmurcia("hola mundo cruel")
print(t.sin_espacios())
