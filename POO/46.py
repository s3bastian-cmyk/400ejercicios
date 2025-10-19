class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def solo_letras(self):
        return "".join(c for c in self.texto if c.isalpha())
x = sebastianmurcia("abc123def!")
print(x.solo_letras())
