cisla = [10, 20, 30, 40]
def vynasob_dvema(seznam):
    i = 0
    while i < len(seznam):
        seznam[i] = seznam[i] * 2
        i += 1

vynasob_dvema(cisla)

print(cisla)