class sebastianmurcia:
    def __init__(self, horas):
        self.horas = horas
    def a_minutos(self):
        return self.horas * 60
h = sebastianmurcia(3)
print(h.a_minutos())