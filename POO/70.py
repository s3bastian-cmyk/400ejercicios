class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def sin_espacios(self):
        return self.palabra.replace(" ", "")
t = sebastianmurcia("python orientado a objetos")
print(t.sin_espacios())
