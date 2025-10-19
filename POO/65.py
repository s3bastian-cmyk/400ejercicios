class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def contar_palabras(self):
        return len(self.texto.split())
c = sebastianmurcia("Python es muy poderoso")
print(c.contar_palabras())