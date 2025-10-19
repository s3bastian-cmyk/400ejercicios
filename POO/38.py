class sebastianmurcia:
    def __init__(self, lado1, lado2, lado3):
        self.l1 = lado1
        self.l2 = lado2
        self.l3 = lado3
    def es_equilatero(self):
        return self.l1 == self.l2 == self.l3
t = sebastianmurcia(3,3,3)
print(t.es_equilatero())
