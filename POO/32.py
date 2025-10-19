class sebastianmurcia:
    def __init__(self, numero):
        self.numero = numero
    def factorial(self):
        f = 1
        for i in range(1, self.numero + 1):
            f *= i
        return f
n = sebastianmurcia(5)
print(n.factorial())
