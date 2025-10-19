class sebastianmurcia:
    def __init__(self, palabra):
        self.palabra = palabra
    def ultima_letra(self):
        return self.palabra[-1]
u = sebastianmurcia("murcia")
print(u.ultima_letra())
