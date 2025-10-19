class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def sin_repetidos(self):
        return "".join(sorted(set(self.texto), key=self.texto.index))
t = sebastianmurcia("murcianmurcia")
print(t.sin_repetidos())