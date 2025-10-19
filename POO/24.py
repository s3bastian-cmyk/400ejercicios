class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def minimo(self):
        return min(self.lista)
x = sebastianmurcia([10, 2, 8, 1])
print(x.minimo())