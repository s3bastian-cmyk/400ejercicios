class sebastianmurcia:
    def __init__(self, numeros):
        self.numeros = numeros
    def suma_pares(self):
        return sum(x for x in self.numeros if x % 2 == 0)
l = sebastianmurcia([1,2,3,4,5,6])
print(l.suma_pares())
