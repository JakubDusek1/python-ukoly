
znamky = [5, 2, 1, 3, 5, 4, 3, 1, 2]          # seznam známek

print(znamky)

#znamky.remove(5)
#print(znamky)

while 5 in znamky:
    znamky.remove(5)
print(znamky)
print()

znamky = [5, 2, 1, 3, 5, 4, 3, 1, 2, 1, 5]
print(znamky)
pocet_prvku = len(znamky)
i = 1
while i <= pocet_prvku:
    vybrany_prvek = znamky.pop(0)    # odebereme prvek ze začátku seznamu
    if vybrany_prvek != 5:
        znamky.append(vybrany_prvek) # pokud to nebyla 5, tak hodím na konec fronty
    i += 1
print(znamky)
print()

# Pročištění seznamu pomocí přímého přístupu k prvku
znamky = [5, 2, 1, 3, 5, 4, 3, 1, 2, 1, 5]
print(znamky)
i = 0   #nastavení na 1. index
while i < len(znamky):
    if znamky[i] == 5:
        znamky.pop(i)
    i += 1
print(znamky)