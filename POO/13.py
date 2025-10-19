class sebastianmurcia:
    def __init__(self, num):
        self.num = num
    def par(self):
        return self.num % 2 == 0
n = sebastianmurcia(8)
print(n.par())