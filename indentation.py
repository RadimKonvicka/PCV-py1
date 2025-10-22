'''
Cviceni 2:

Vytvorte libovolne pojmenovanou vlastni funkci s minimalne jednim parametrem, v niz vyuzijete cyklus for, 
aspon jednu podminku if a funkci print(). Dodrzte spravne odsazovani kodu a opatrete funkci strucnou dokumentaci.
Do konzole vypiste nejprve docstring vasi funkce a potom zavolejte funkci samotnou.
'''

def vypis_cisla(n):
    """
    Funkce vypise cisla od 1 do n a ke kazdemu rekne,
    jestli je sude nebo liche.
    """
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i, "- sude cislo")
        else:
            print(i, "- liche cislo")

print(vypis_cisla.__doc__)
vypis_cisla(10)
