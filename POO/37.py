class sebastianmurcia:
    def __init__(self, precio):
        self.precio = precio
    def iva(self):
        return self.precio * 1.19
p = sebastianmurcia(1000)
print(p.iva())
