class sebastianmurcia:
    def __init__(self, numero):
        self.numero = numero
    def es_multiplo_de(self, divisor):
        return self.numero % divisor == 0
n = sebastianmurcia(20)
print(n.es_multiplo_de(5))

