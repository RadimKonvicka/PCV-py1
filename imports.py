'''
Cviceni 4:

Pouzijte vhodne moduly v Pythonu (vcetne jejich pripadne instalace) k tomu, abyste: 
1) vypsali aktualni datum a cas
2) vypsali datum velikonocni nedele (easter) v nasledujicich 5 letech
3) vypsali nejblizsi rok, v nemz bude Stedry den v nedeli
'''

import datetime
from dateutil import easter

print("Aktualni datum a cas:")
print(datetime.datetime.now())
print()

print("Datum Velikonoc pro nasledujicich 5 let:")
rok = datetime.datetime.now().year
for i in range(1, 6):
    print(f"{rok + i}: {easter.easter(rok + i)}")
print()

print("Nejblizsi rok, kdy bude Stedry den v nedeli:")
rok = datetime.datetime.now().year
while True:
    vanoce = datetime.date(rok, 12, 24)
    if vanoce.weekday() == 6:
        print(f"Stedry den bude v nedeli v roce {rok}")
        break
    rok += 1
