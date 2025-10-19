class sebastianmurcia:
    def __init__(self, numero):
        self.numero = numero
    def tabla(self):
        return [self.numero * i for i in range(1, 11)]
n = sebastianmurcia(5)
print(n.tabla())
