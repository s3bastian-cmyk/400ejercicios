class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def cuadrados(self):
        return [x**2 for x in self.lista]
l = sebastianmurcia([1, 2, 3, 4])
print(l.cuadrados())
