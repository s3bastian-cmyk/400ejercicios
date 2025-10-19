class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def contar_mayusculas(self):
        return sum(1 for c in self.texto if c.isupper())
t = sebastianmurcia("Hola Mundo PYTHON")
print(t.contar_mayusculas())
