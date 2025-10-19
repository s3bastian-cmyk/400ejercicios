class sebastianmurcia:
    def __init__(self, numero):
        self.numero = numero
    def digitos(self):
        return len(str(self.numero))
n = sebastianmurcia(123456)
print(n.digitos())
