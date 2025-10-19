class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def suma_impares(self):
        return sum(x for x in self.lista if x % 2 != 0)
s = sebastianmurcia([1,2,3,4,5,6])
print(s.suma_impares())
