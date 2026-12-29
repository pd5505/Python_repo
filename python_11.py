class Organizm:
    def __init__(self, nazwa, rodzaj):
        self.nazwa = nazwa
        self.rodzaj = rodzaj
        
    def opisz(self):
        return f"Organizm: {self.nazwa}, Rodzaj: {self.rodzaj}"

organizm = Organizm("kot", "domowy")
print(organizm.opisz())
