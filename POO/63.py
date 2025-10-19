class sebastianmurcia:
    def __init__(self, numero):
        self.numero = numero
    def es_positivo(self):
        return self.numero > 0
n = sebastianmurcia(-5)
print(n.es_positivo())
