cisla = [10, 20, 30, 40]

def otoc_seznam(seznam):
    novy = []
    i = len(seznam) - 1
    while i >= 0:
        novy.append(seznam[i])
        i -= 1
    return novy

vysledek = otoc_seznam(cisla)
print(vysledek)