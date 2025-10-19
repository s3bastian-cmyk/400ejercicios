class SebastianMurcia:
    def sumar(self, a, b): return a + b
    def restar(self, a, b): return a - b
    def multiplicar(self, a, b): return a * b
    def dividir(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Error: división por cero"
calc = SebastianMurcia()
print("Suma:", calc.sumar(10, 5))
print("División:", calc.dividir(10, 2))
