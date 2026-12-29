class Organizm:
    def __init__(self, nazwa, rodzaj):
        self.nazwa = nazwa
        self.rodzaj = rodzaj #utworzenie i zdefiniowanie klasy Organizm
        
    def opisz(self):
        return f"Organizm: {self.nazwa}, Rodzaj: {self.rodzaj}"
    def __str__(self):
        return self.opisz()
    @staticmethod
    def transkrybuj(sekwencja):
        return sekwencja.replace('T', 'U') #utworznie metody statycznej transkrybuj
    
class Bakteria(Organizm):
        def __init__(self, nazwa, rodzaj, kształt):
            super().__init__(nazwa, rodzaj)
            self.kształt = kształt #dodanie argumentu kształt do klasy dziedzicznej Bakteria
        def opisz(self):
            return f'{super().opisz()}, Kształt: {self.kształt}'
        

e_coli = Bakteria("Escherichia coli", "Bakteria G-", "pałeczka")
s_aureus = Bakteria("Staphylococcus aureus", "Bakteria G+ chorobotwórcza", "gronkowiec")
n_meningitidis = Bakteria("Neisseria meningitidis", "Bakteria G- chorobotwórcza", "dwoinka")
print(e_coli)
print(s_aureus)
print(n_meningitidis)
print(Organizm.transkrybuj('ATTGCCCATATAC'))