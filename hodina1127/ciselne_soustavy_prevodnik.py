def cifra_na_znak(hodnota):
    if hodnota >= 0 and hodnota <= 9:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    elif hodnota == 15:
        return "F"
    return ""

# převod DEC do jiné číselné soustavy
def preved_soustavu(cislo, zaklad):    # základ HEX je 16, základ BIN je 2, základ OCT je 8 a základ DEC je 10
    if cislo < 0:
        return None
    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None
    if cislo == 0:
        return "0"
    
    vysledek = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        vysledek = cifra_na_znak(zbytek) + vysledek
        cislo//= zaklad           # cislo = cislo// zaklad
        
    return vysledek   


print(preved_soustavu (6,2))    # převedu 6 na dvojkové číslo
print(preved_soustavu (25,16))    # převedu 6 na HEX číslo


print ("PŘEVODNÍ TABULKA")      # závěrečná část s uživatelským vstupem
pocatecni_cislo = int(input("Zadejte počáteční číslo intervalu: "))
konec_intervalu = int(input("Zadejte koncové číslo intervalu: "))
print("(DEC/BIN/OCT/HEX)")
print("-" * 17)
aktualni = pocatecni_cislo
while aktualni <= konec_intervalu:
    dec = preved_soustavu(aktualni, 10)
    bin = preved_soustavu(aktualni, 2)
    oct = preved_soustavu(aktualni, 8)
    hex = preved_soustavu(aktualni, 16)

    print(f"{dec}\t{bin}\t{oct}\t{hex}")

    aktualni += 1
