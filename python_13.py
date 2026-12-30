import os
import biologia #import własnego modułu biologia.py
import datetime

nowy_katalog = "dane_bio"
if not os.path.exists(nowy_katalog):
    os.mkdir(nowy_katalog) #utworzenie katalogu 'dane_bio'
    print(f"Katalog '{nowy_katalog}' został utworzony.")
    
print(biologia.opis_komórki()) #wywołanie funkcji 'opis_komórki' z biologia.py

wynik = biologia.licz_nukleotydy() #wywołanie funkcji licz nukleotydy, zapytanie użytkownika o sekwencję, policzenie nukleotydów i zapisanie w zmiennej 'wynik'
print(wynik)

data = datetime.datetime.now()
print(data) # wywołanie teraźniejszej daty
    
ścieżka_do_pliku = os.path.join(nowy_katalog, "nukleotydy.txt")
with open(ścieżka_do_pliku, 'w') as plik:
    plik.write(f"{str(wynik)}\n") #zapisanie wyniku liczenia nukleotydów i nowa linia w pliku nukleotydy.txt
    plik.write(str(data)) #zapisanie teraźniejszej daty do pliku nukleotydy.txt
