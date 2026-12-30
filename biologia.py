from collections import Counter
def opis_komórki():
    return "Komórka to podstawowa jednostka życia"
def licz_nukleotydy():
    sekwencja = input("Wpisz dowolną sekwencję DNA: ")
    return dict(Counter(sekwencja))
