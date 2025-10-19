class sebastianmurcia:
    def __init__(self, horas, tarifa):
        self.horas = horas
        self.tarifa = tarifa
    def pago(self):
        return self.horas * self.tarifa
t = sebastianmurcia(40, 10)
print(t.pago())

