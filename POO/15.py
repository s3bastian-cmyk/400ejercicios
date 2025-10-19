class sebastianmurcia:
    def __init__(self, numeros):
        self.numeros = numeros
    def promedio(self):
        return sum(self.numeros)/len(self.numeros)
a = sebastianmurcia([2,4,6,8])
print(a.promedio())

