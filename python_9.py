dogmat_BM = {'geny', 'transkrypty', 'białka'}
geny_now = {
    'IGF1' : 'wzrost komórek',
    'MKI67' : 'proliferacja komórek',
    'HLA' : 'układ zgodności tkankowej'
}
geny_now['SPANX'] = 'prawidłowa produkcja plemników'
dogmat_BM.add('metabolity')
print(dogmat_BM)
if 'geny' in dogmat_BM:
    print("geny są podstawą Dogmatu o biologii molekularnej")
if 'MKI67' in geny_now:
    print('nadekspresja białka Ki-67 kodowanego przez gen MKI67 jest markerem nowotworowym')
dogmat_BM.remove('białka')
print(dogmat_BM)
for klucz, wartość in geny_now.items():
    print(f'{klucz}: {wartość}')
licznik_zbiór = len(dogmat_BM)
if licznik_zbiór < 3:
    print('liczba elementów w zbiorze dogmat_BM jest większa od trzech')
else:
    print('liczba elemntów w zbiorze dogmat_BM jest mniejsza, lub równa trójce')
if 'HLA' in geny_now:
    print('HLA jest jednym z ważnych genów w procesie nowotworzenia')
połączenie = dogmat_BM.union(geny_now)
print(połączenie)