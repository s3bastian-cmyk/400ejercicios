class sebastianmurcia:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def promedio(self):
        return (self.a + self.b + self.c) / 3
p = sebastianmurcia(5, 10, 15)
print(p.promedio())