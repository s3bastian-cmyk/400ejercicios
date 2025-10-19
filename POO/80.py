class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def numeros_impares(self):
        return [n for n in self.lista if n % 2 != 0]
l = sebastianmurcia([1,2,3,4,5,6,7,8])
print(l.numeros_impares())
