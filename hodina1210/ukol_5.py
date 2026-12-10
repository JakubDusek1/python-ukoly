def vyber_kladna(cisla):
    kladna = []
    index = 0
    
    while index < len(cisla):
        if cisla[index] > 0:
            kladna.append(cisla[index])
        index += 1
        
    return kladna

moje_cisla = [-5, 3, 0, 12, -1, 8]
vysledek = vyber_kladna(moje_cisla)
print(vysledek)  