class sebastianmurcia:
    def __init__(self, base, exponente):
        self.base = base
        self.exponente = exponente
    def potencia(self):
        return self.base ** self.exponente
p = sebastianmurcia(2, 5)
print(p.potencia())
