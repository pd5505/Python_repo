dogmat_BM = {'geny', 'transkrypty', 'białka'}
geny_now = {
    'IGF1' : 'wzrost komórek',
    'MKI67' : 'proliferacja komórek',
    'HLA' : 'układ zgodności tkankowej'
}
geny_now['SPANX'] = 'prawidłowa produkcja plemników' #dodanie pary klucz:wartość do słownika genów nowotworowych
dogmat_BM.add('metabolity') #dodanie elementu do zbioru
print(dogmat_BM)
if 'geny' in dogmat_BM:
    print("geny są podstawą Dogmatu o biologii molekularnej") #instrukcja warunkowa
if 'MKI67' in geny_now:
    print('nadekspresja białka Ki-67 kodowanego przez gen MKI67 jest markerem nowotworowym')
dogmat_BM.remove('białka') #usunięcie elementu 'białka' ze zbioru dogmat_BM
print(dogmat_BM)
for klucz, wartość in geny_now.items():
    print(f'{klucz}: {wartość}') #iterowanie po zawartości słownika
licznik_zbiór = len(dogmat_BM)
if licznik_zbiór < 3:
    print('liczba elementów w zbiorze dogmat_BM jest większa od trzech') 
else:
    print('liczba elemntów w zbiorze dogmat_BM jest mniejsza, lub równa trójce') #pętla warunkowa z if i else
if 'HLA' in geny_now:
    print('HLA jest jednym z ważnych genów w procesie nowotworzenia')
połączenie = dogmat_BM.union(geny_now) #połączeniue słownika i zbioru razem
print(połączenie)
