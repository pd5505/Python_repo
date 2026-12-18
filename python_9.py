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