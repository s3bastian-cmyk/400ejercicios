class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def palabras_unicas(self):
        return set(self.texto.split())
t = sebastianmurcia("hola hola mundo mundo python")
print(t.palabras_unicas())

