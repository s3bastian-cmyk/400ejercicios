class sebastianmurcia:
    def __init__(self, frase):
        self.frase = frase
    def a_lista(self):
        return list(self.frase)
f = sebastianmurcia("Python")
print(f.a_lista())
