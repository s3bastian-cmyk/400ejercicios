class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def palabras_largas(self):
        return [p for p in self.texto.split() if len(p) > 4]
x = sebastianmurcia("Hola mundo desde python orientado a objetos")
print(x.palabras_largas())
