def charakterystyka_białka (sekwencja, masa, punkt_izo, nazwa):
    wynik = f'Długość sekwencji: {len(sekwencja)} aa, Masa: {masa} Da, pI: {punkt_izo}, Nazwa: {nazwa}'
    return wynik #zdefiniowanie funkcji
print(charakterystyka_białka('MGKISSLPTQLFKCCFCDFLKVKMHTMSSSHLFYLALCLLTFTSSATAGPETLCGAELVDALQFVCGDRGFYFNKPTGYGSSSRRAPQTGIVDECCFRSCDLRRLEMYCAPLKPAKSARSVRAQRHTDMPKTQKYQPPSTNKNTKSQRRKGWPKTHPGGEQKEGTEASLQIRGKKKEQRREIGSRNAECRGKKGK', masa=21841, punkt_izo=4.8, nazwa='IGF1'))

def sumuj_cechy_białek(**kwargs):
    for klucz, wartość in kwargs.items():
        print(f'{klucz}: {wartość}') #wypisuje wszystkie pary klucz:wartość
    if 'masa' in kwargs:
        print(f"Suma mas: {sum(kwargs['masa'])}") #wypisuje sumę mas białek
    if 'pI' in kwargs:
        print(f"Średni punkt izoelektryczny: {sum(kwargs['pI']) / len(kwargs['pI'])}") #wypisuje średnią pI białek
print(sumuj_cechy_białek(nazwa = ['IGF1', 'INS'],
                         masa = [21841, 5808],
                         pI = [4.8, 5.3]))