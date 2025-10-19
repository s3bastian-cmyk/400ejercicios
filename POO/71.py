class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def contar_caracteres(self):
        return len(self.texto)
x = sebastianmurcia("Sebastian")
print(x.contar_caracteres())
