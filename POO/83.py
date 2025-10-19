class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def capitalizar(self):
        return self.texto.title()
t = sebastianmurcia("hola desde python")
print(t.capitalizar())