print("==========================================")
print("PROGRAM PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")
print("==========================================")

def čtverec (strana):
    x = 0
    while (x<strana):
        print ("*" * strana)
        x += 1

def obdelník (sirka, vyska):
    x = 0
    while (x<vyska):
        print ("*" * sirka)
        x += 1

def nevyplneny_ctverec(strana):
    x = 0
    while x < strana:
        if x == 0 or x == strana - 1:
            print("*" * strana)
        else:
            print("*" + " " * (strana - 2) + "*")
        x += 1

def nevyplneny_obdelnik(sirka, vyska):
  x = 0
  while x < vyska:
    if x == 0 or x == vyska - 1:
      print("*" * sirka)
    else:
      print("*" + " " * (sirka - 2) + "*")
    x += 1
      
def trojuhelnik_levy(n):
  if n <= 0:
    return None
  i = 1
  vysledek = ""
  while i <= n:
    vysledek += "*" * i + "\n"
    i += 1
  return vysledek.strip("\n")

def trojuhelnik_pravy(n):
  if n <= 0:
    return None
  i = 1
  vysledek = ""
  while i <= n:
    mezery = " " * (n - i)
    hvezdicky = "*" * i
    vysledek += mezery + hvezdicky + "\n"
    i += 1
  return vysledek.strip("\n")

def trojuhelnik_rovnoramenny(zakladna):
  if zakladna <= 0:
    return None
  if zakladna % 2 == 1:
    vyska = (zakladna + 1) // 2
  else:
    vyska = zakladna // 2
  i = 0
  vysledek = ""
  while i < vyska:
    if zakladna % 2 == 1:
      hvezdicky = 1 + (2 * i)
    else:
      hvezdicky = 2 + (2 * i)
    mezery = (zakladna - hvezdicky) // 2
    vysledek += " " * mezery + "*" * hvezdicky + "\n"
    i += 1
  return vysledek.strip("\n")