sekwencja_1 = ['A', 'T', 'G', 'C', 'A', 'T', 'G', 'G'] #utworzenie listy
zasady_N = ('Adenina', 'Tymina', 'Cytozyna', 'Guanina') #utworzenie krotki
print(sekwencja_1[0]) #druk pierszego i ostatniego elementu listy / krotki
print(sekwencja_1[-1])
print(zasady_N[0])
print(zasady_N[-1])
sekwencja_1[2] = 'A' #modyfikacja listy
print(sekwencja_1)
sekwencja_1.append('C') #dodanie elementu na końcu listy
for nukleotyd in sekwencja_1: #iteracja listy / krotki
    print(nukleotyd)
for zasada in zasady_N:
    print(zasada)
dwa_wiazania_H = [n for n in sekwencja_1 if n in ['A', 'T']] #list comprehension
print(dwa_wiazania_H)