'''
Cviceni 3:

Vytvorte originalni aplikaci v Pythonu, v niz pozadate uzivatele o ruzne vstupni udaje a
vyuzijete na maximum moznosti vystupu do konzole. Muzes to byt vtipny dotaznik, jednoduchy test nebo pruvodce.
'''

print("Vitej v programu VIRTUALNI INSTALATOR!!!!!!")
print("-----------------------------------")
print("Tento program te provede fiktivni instalaci noveho softwaru")
print()

jmeno = input("Zadej sve jmeno: ")
verze = input("Zadej cislo verze, kterou chceS instalovat (napr. 1.0): ")
souhlas = input("Vazne chces vytvorit tento soubor???? (ano/ne): ")

if souhlas.lower() == "ano":
    print()
    print("Dekujei,", jmeno + "!")
    print("Zahajuje se instalace verze", verze)
    for krok in range(1, 6):
        print("Instaluji krok", krok, "z 5...")
    print("Instalace byla dokoncena uspesne, jupi juchu")
    print("LOADING....")
    print()
    print("Vitej,", jmeno)
else:
    print()
    print("Instalace se zrusila. Bez tveho souhlasu nelze pokracovat")
