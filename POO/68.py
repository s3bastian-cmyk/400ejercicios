class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def promedio(self):
        return sum(self.lista) / len(self.lista)
p = sebastianmurcia([10, 20, 30, 40])
print(p.promedio())
