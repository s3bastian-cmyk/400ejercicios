class sebastianmurcia:
    def __init__(self, lado):
        self.lado = lado
    def area(self):
        return self.lado ** 2
c = sebastianmurcia(5)
print(c.area())
