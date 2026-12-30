from collections import Counter #import Counter do własnego modułu biologia.py
def opis_komórki():
    return "Komórka to podstawowa jednostka życia" #utworzenie funkcji opis_komórki
def licz_nukleotydy():
    sekwencja = input("Wpisz dowolną sekwencję DNA: ") #użytkownik sam wpisuje swoją sekwencję, a program policzy wystąpienie nukloetydów
    return dict(Counter(sekwencja)) #untorzenie funkcji licz_nukleotydy na podstawie modułu Counter
