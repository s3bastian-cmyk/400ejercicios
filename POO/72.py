class sebastianmurcia:
    def __init__(self, lista):
        self.lista = lista
    def producto(self):
        r = 1
        for i in self.lista:
            r *= i
        return r
p = sebastianmurcia([1,2,3,4])
print(p.producto())
