class Organizm:
    def __init__(self, nazwa, rodzaj):
        self.nazwa = nazwa
        self.rodzaj = rodzaj
        
    def __str__(self):
        return f"Organizm: {self.nazwa}, Rodzaj: {self.rodzaj}"
    def opisz(self):
        opis = str(self)
        return f"Opis: {opis}."
    
organizm = Organizm("kot", "domowy")
print(organizm.opisz())