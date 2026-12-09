# ==========================================
# PROGRAM PRO KRESLENÍ GEOMETRICKÝCH TVARŮ
# ==========================================

def ctverec(velikost):
    if velikost <= 0:
        return None
    
    i = 0
    while i < velikost:
        print("*" * velikost)
        i += 1

def obdelnik(a, b):
    if a <= 0 or b <= 0:
        return None
    
    i = 0
    while i < b:
        print("*" * a)
        i += 1

def nevyplneny_ctverec(velikost):
    if velikost <= 0:
        return None
    
    if velikost == 1:
        print("*")
        return

    print("*" * velikost)
    
    i = 1
    while i < velikost - 1:
        print("*" + " " * (velikost - 2) + "*")
        i += 1
        
    print("*" * velikost)

def nevyplneny_obdelnik(a, b):
    if a <= 0 or b <= 0:
        return None
    
    if b == 1:
        print("*" * a)
        return

    print("*" * a)
    
    i = 1
    while i < b - 1:
        if a == 1:
            print("*")
        else:
            print("*" + " " * (a - 2) + "*")
        i += 1
        
    print("*" * a)

def levy_trojuhelnik(velikost):
    if velikost <= 0:
        return None
    
    i = 0
    while i < velikost:
        print("*" * (i + 1))
        i += 1

def pravy_trojuhelnik(velikost):

    if velikost <= 0:
        return None
    
    i = 0
    while i < velikost:
        mezery = velikost - (i + 1)
        hvezdicky = i + 1
        print(" " * mezery + "*" * hvezdicky)
        i += 1

def rovnoramenny_trojuhelnik(zakladna):
    if zakladna <= 0:
        return None

    radek_celkem = (zakladna + 1) // 2
    start_hvezd = 2 if zakladna % 2 == 0 else 1
    
    i = 0
    while i < radek_celkem:
        hvezdicky = start_hvezd + (2 * i)
        mezery = (zakladna - hvezdicky) // 2
        print(" " * mezery + "*" * hvezdicky)
        i += 1

print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

pokracovat = "ano"
while pokracovat == "ano":
    volba = input("Jaký obrazec chceš vykreslit? ").strip().lower()
    
    if volba == "c":
        try:
            vel = int(input("Jak velká má být jeho strana? "))
            vysledek = ctverec(vel)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celé číslo.")
            
    elif volba == "o":
        try:
            a = int(input("Zadej délku strany a: "))
            b = int(input("Zadej délku strany b: "))
            vysledek = obdelnik(a, b)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celá čísla.")
            
    elif volba == "cn":
        try:
            vel = int(input("Jak velká má být jeho strana? "))
            vysledek = nevyplneny_ctverec(vel)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celé číslo.")
            
    elif volba == "on":
        try:
            a = int(input("Zadej délku strany a: "))
            b = int(input("Zadej délku strany b: "))
            vysledek = nevyplneny_obdelnik(a, b)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celá čísla.")
            
    elif volba == "tpl":
        try:
            vel = int(input("Jak vysoký má být? "))
            vysledek = levy_trojuhelnik(vel)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celé číslo.")
            
    elif volba == "tpp":
        try:
            vel = int(input("Jak vysoký má být? "))
            vysledek = pravy_trojuhelnik(vel)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celé číslo.")
            
    elif volba == "tr":
        try:
            zakl = int(input("Jaká má být délka základny? "))
            vysledek = rovnoramenny_trojuhelnik(zakl)
            if vysledek is None:
                print("Chyba: Zadána neplatná hodnota (<= 0).")
        except ValueError:
            print("Chyba: Zadej celé číslo.")
    else:
        print("Neznámý tvar. Zkus to znovu.")
        
    pokracovat = input("Chceš vykreslit další obrazec? ").strip().lower()

print("DĚKUJI ZA POUŽITÍ PROGRAMU")