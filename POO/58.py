class sebastianmurcia:
    def __init__(self, año):
        self.año = año
    def bisiesto(self):
        return self.año % 4 == 0 and (self.año % 100 != 0 or self.año % 400 == 0)
a = sebastianmurcia(2024)
print(a.bisiesto())
