class sebastianmurcia:
    def __init__(self, x, y):
        self.x = x; self.y = y
    def __add__(self, otro):
        return(self.x + otro.x, self.y + otro.y)
    def __str__(self):
        return f"({self.x},{self.y})"

