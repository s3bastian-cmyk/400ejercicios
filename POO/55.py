class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def sin_duplicados(self):
        return list(set(self.lista))
l = sebastianmurcia([1,2,2,3,3,4])
print(l.sin_duplicados())
