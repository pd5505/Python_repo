sekwencja1 = 'AGGCC'
sekwencja2 = 'TATA'
sekwencja_suma = sekwencja1 + sekwencja2 #konkatenacja dwóch sekwencji DNA
print(sekwencja_suma)
fragment = sekwencja_suma[4:9] #wycięcie części sekwencji string slicing
print(fragment)
zmiana = sekwencja_suma.replace("AGG", "TTC") # zamiana AGG na TTC
print(zmiana)
pozycja_TATA = sekwencja_suma.find("TATA") #znalezienie sekwencji TATA
opis = f"Sekwencja DNA składa się z dwóch mniejszych sekwencji {sekwencja1} i {sekwencja2}, \na razem wygląda ona tak: {sekwencja_suma}" #f-string
print(opis)