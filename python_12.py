try:
    with open('sekwencje.txt', 'r') as plik:
        zawartość = plik.read()
        print(zawartość) #otwarcie i odczyt pliku
except FileNotFoundError:
    print("Nie znaleziono pliku z sekwencją DNA.") #obsługa błędu i informacja zwrotna
    
DNA = input("Podaj sekwencję DNA: ") #moduł input do wpisania sekwencji

class NieprawidłowaSekwencjaDNA(Exception):
    def __init__(self, sekwencja, wiadomość="Sekwencja zawiera inne znaki niż 'A', 'C', 'G', 'T'"):
        self.sekwencja = sekwencja
        self.wiadomość = wiadomość
        super().__init__(self.wiadomość) #klasa obsługi wyjątku nieprawodłowej sekwencji DNA
def sprawdz_sekwencje_DNA(sekwencja):
    dozwolone_nukleotydy = set('ATCG')
    if not set(sekwencja.upper()).issubset(dozwolone_nukleotydy):
        raise NieprawidłowaSekwencjaDNA(sekwencja) #instrukcja if not opisuje co robić, gdy sekwencja zawiera inne znaki niż dozwolone
    return "Sekwencja prawidłowa" #wynik, gdy sekwencja jest prawidłowa
try:
    wynik = sprawdz_sekwencje_DNA(DNA)
    print(wynik)
except NieprawidłowaSekwencjaDNA as e:
    print(f'Błąd: {e.wiadomość}')
    print(f'Problematyczna sekwencja: {e.sekwencja}') #skierowanie na sekwencję, w której jest błąd