Pojazd = True #deklaracja zmiennej boolean
Jedzie_po_torach = True
Liczba_kół = 4 #przypisanie wartości zmiennej
Liczba_szyn = 2
print(bool(Pojazd)) 
print(bool(Jedzie_po_torach))
print(bool(Liczba_kół))
print(2 ** 4) #operacje arytmetyczne
print(3 + 2)
print(16 * 3)
Liczba_kół *= 6 #operatory przypisania do zmiany wartości
Liczba_kół /= 3
Liczba_kół %= 3
Liczba_szyn += 1
Liczba_szyn /= 3
print(Liczba_kół)
print(Liczba_szyn)
print("Liczba szyn jest mniejsza niż liczba kół:", Liczba_szyn < Liczba_kół) #operatory porównania
Pociąg = Pojazd and Jedzie_po_torach #operatory logiczne
Samochód = Pojazd and not Jedzie_po_torach
print("Czy to pociąg?", Pociąg)