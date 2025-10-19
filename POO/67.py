class sebastianmurcia:
    def __init__(self, n):
        self.n = n
    def fibonacci(self):
        a, b = 0, 1
        sec = []
        for _ in range(self.n):
            sec.append(a)
            a, b = b, a + b
        return sec
f = sebastianmurcia(10)
print(f.fibonacci())
