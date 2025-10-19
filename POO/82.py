class sebastianmurcia:
    def __init__(self, precio):
        self.precio = precio
    def con_iva(self):
        return round(self.precio * 1.19, 2)
p = sebastianmurcia(5000)
print(p.con_iva())
