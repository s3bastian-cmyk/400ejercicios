class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def eliminar_vocales(self):
        return "".join(c for c in self.texto if c.lower() not in "aeiou")
t = sebastianmurcia("Sebastian Murcia")
print(t.eliminar_vocales())
