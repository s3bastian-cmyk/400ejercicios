class sebastianmurcia:
    def __init__(self, dias):
        self.dias = dias
    def a_semanas(self):
        return self.dias / 7
s = sebastianmurcia(21)
print(s.a_semanas())
