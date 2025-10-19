class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def palabras_en_mayusculas(self):
        return [p for p in self.texto.split() if p.isupper()]
t = sebastianmurcia("HOLA soy SEBASTIAN de MURCIA")
print(t.palabras_en_mayusculas())
