class sebastianmurcia:
    def __init__(self, edad):
        self.edad = edad
    def mayor_edad(self):
        return self.edad >= 18
e = sebastianmurcia(17)
print(e.mayor_edad())
