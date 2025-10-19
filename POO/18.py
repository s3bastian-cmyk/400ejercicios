class sebastianmurcia:
    def __init__(self, texto):
        self.texto = texto
    def es_palindromo(self):
        t = self.texto.replace(" ", "").lower()
        return t == t[::-1]
p = sebastianmurcia("Anita lava la tina")
print(p.es_palindromo())
