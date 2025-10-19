class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def promedio_ponderado(self, pesos):
        return sum(x * y for x, y in zip(self.lista, pesos)) / sum(pesos)
p = sebastianmurcia([3, 4, 5])
print(p.promedio_ponderado([1, 2, 3]))
