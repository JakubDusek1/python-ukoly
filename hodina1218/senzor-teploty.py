def vypocitej_prumer(teploty):
  return sum(teploty) / len(teploty)


def najdi_nejnizsi(teploty):
  return min(teploty)


def analyzuj_podprumerne(teploty, prumer):
  dny_nazvy = [
      "pondělí",
      "úterý",
      "středa",
      "čtvrtek",
      "pátek",
      "sobota",
      "neděle",
  ]
  pocet = 0
  podprumerne_teploty = []
  podprumerne_dny = []

  for i, teplota in enumerate(teploty):
    if teplota < prumer:
      pocet += 1
      podprumerne_teploty.append(teplota)
      podprumerne_dny.append(f"{i + 1}. den ({dny_nazvy[i]})")

  return pocet, podprumerne_teploty, podprumerne_dny


def main():
  dny_v_tydnu = [
      "pondělí",
      "úterý",
      "středa",
      "čtvrtek",
      "pátek",
      "sobota",
      "neděle",
  ]
  teploty = []

  print("Zadejte denní teploty pro jednotlivé dny v týdnu:")
  for den in dny_v_tydnu:
    while True:
      try:
        teplota = float(input(f"Zadejte teplotu pro {den}: "))
        teploty.append(teplota)
        break
      except ValueError:
        print("Neplatný vstup. Zadejte prosím platné číslo.")

  prumer = vypocitej_prumer(teploty)
  nejnizsi = najdi_nejnizsi(teploty)
  pocet_pod, seznam_pod, dny_pod = analyzuj_podprumerne(teploty, prumer)

  print("\n" + "=" * 30)
  print(" VÝSLEDKY ANALÝZY TEPLOT ")
  print("=" * 30)
  print(f"Zadané teploty: {teploty}")
  print(f"Průměrná týdenní teplota: {prumer:.2f} °C")
  print(f"Nejnižší naměřená teplota: {nejnizsi} °C")
  print(f"Počet dnů s podprůměrnou teplotou: {pocet_pod}")

  if pocet_pod > 0:
    print(f"Konkrétní podprůměrné teploty: {seznam_pod}")
    print(f"Dny s podprůměrnou teplotou: {', '.join(dny_pod)}")
  else:
    print("Žádná teplota nebyla podprůměrná (všechny byly stejné nebo vyšší).")


if __name__ == "__main__":
  main()