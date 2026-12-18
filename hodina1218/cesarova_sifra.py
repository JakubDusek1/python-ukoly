def caesar(vstup, posun, desifrovat=False):
    if desifrovat:
        posun = -posun
        
    vystup = ""
    index = 0
    while index < len(vstup):
        znak = vstup[index]
        kod = ord(znak)
        
        if kod >= 65 and kod <= 90:
            kod += posun
            if kod > 90:
                kod -= 26
            elif kod < 65:
                kod += 26
            vystup += chr(kod)
        else:
            vystup += znak
            
        index += 1
    return vystup


sifrovany_text = "ABCXYZ"

sifra = caesar(sifrovany_text, 3, desifrovat=False)

puvodni_text = caesar(sifra, 3, desifrovat=True)

print(f"Původní text: {sifrovany_text}")
print(f"Zašifrováno:  {sifra}")
print(f"Dešifrováno:  {puvodni_text}")