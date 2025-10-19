class sebastianmurcia:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.salario = salario
    def aumento(self, porcentaje):
        return self.salario + (self.salario * porcentaje / 100)
emp = sebastianmurcia("Carlos", 2000)
print(emp.aumento(10))
