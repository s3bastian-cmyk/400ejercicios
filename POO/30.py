class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def ordenar(self):
        return sorted(self.lista)
l = sebastianmurcia([4, 1, 7, 3])
print(l.ordenar())
