class sebastianmurcia:
    def __init__(self, precio, descuento):
        self.precio = precio
        self.descuento = descuento
    def aplicar(self):
        return self.precio - (self.precio * self.descuento / 100)
d = sebastianmurcia(100, 10)
print(d.aplicar())
