class sebastianmurcia:
    def __init__(self, horas):
        self.horas = horas
    def a_segundos(self):
        return self.horas * 3600
h = sebastianmurcia(2)
print(h.a_segundos())
