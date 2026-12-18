def no_diakr(text):
    s_diakritikou = [ "Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž" ] 
    bez_diakritiky = [ "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z" ]
    text_vystup = ""
    j = 0
    while j < len(text):
        pismeno = text[j]
        i = 0
        while i < len(s_diakritikou):
            if pismeno == s_diakritikou[i]:
                pismeno = bez_diakritiky[i]
                break
            i += 1
        text_vystup += pismeno
        j += 1
    return text_vystup


def preloz_do_morseovky(text):
    cisty_text = no_diakr(text.upper())
    abeceda = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", " "]
    morse_kody = [".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--..", "/"]

    morse_vystup = ""
    j = 0
    while j < len(cisty_text):
        pismeno = cisty_text[j]

        i = 0
        nasel = False
        while i < len(abeceda):
            if pismeno == abeceda[i]:
                morse_vystup += morse_kody[i] + " "  # mezera pro lepší čitelnost mezi znaky
                nasel = True
                break
            i += 1
            
        j += 1

    return morse_vystup    


# Testování
veta = "Křoví Krásný Kočička"
print("Původní text:", veta)
print("Morseovka:", preloz_do_morseovky(veta))