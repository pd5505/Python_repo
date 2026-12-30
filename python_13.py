import os
import biologia
import datetime

nowy_katalog = "dane_bio"
if not os.path.exists(nowy_katalog):
    os.mkdir(nowy_katalog)
    print(f"Katalog '{nowy_katalog}' został utworzony.")
    
print(biologia.opis_komórki())    

wynik = biologia.licz_nukleotydy()
print(wynik)

data = datetime.datetime.now()
print(data)
    
ścieżka_do_pliku = os.path.join(nowy_katalog, "nukleotydy.txt")
with open(ścieżka_do_pliku, 'w') as plik:
    plik.write(f"{str(wynik)}\n")
    plik.write(str(data))
