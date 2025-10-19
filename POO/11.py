class sebastianmurcia:
    def __init__(self, celsius):
        self.celsius = celsius
    def a_fahrenheit(self):
        return (self.celsius * 9/5) + 32
t = sebastianmurcia(25)
print(t.a_fahrenheit())
