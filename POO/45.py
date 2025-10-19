class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def suma_total(self):
        return sum(self.lista)
s = sebastianmurcia([5, 10, 15])
print(s.suma_total())
