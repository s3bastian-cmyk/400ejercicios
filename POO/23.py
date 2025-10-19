class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def contar_letras(self, letra):
        return self.texto.lower().count(letra.lower())
t = sebastianmurcia("Sebastian Murcia")
print(t.contar_letras("a"))
