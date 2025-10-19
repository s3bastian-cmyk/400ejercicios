class sebastianmurcia:
    def __init__(self, temperatura):
        self.temperatura = temperatura
    def es_frio(self):
        return self.temperatura < 15
t = sebastianmurcia(10)
print(t.es_frio())
