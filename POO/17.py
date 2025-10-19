class sebastianmurcia:
    def __init__(self, frase):
        self.frase = frase
    def contar_palabras(self):
        return len(self.frase.split())
f = sebastianmurcia("hola mundo desde python")
print(f.contar_palabras())
