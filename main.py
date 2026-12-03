TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

UZIVATELE = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123",
}

jmeno = input("username:")
heslo = input("password:")

vybrany_text = None
oddelovac = "-" * 40

if jmeno not in UZIVATELE or UZIVATELE[jmeno] != heslo:
    print("unregistered user, terminating the program..")
else:
    print(oddelovac)
    print(f"Welcome to the app, {jmeno}")
    print(f"We have {len(TEXTS)} texts to be analyzed.")
    print(oddelovac)

    if not TEXTS:
        print("Žádný text není k dispozici.")
    else:
        vyzva = f"Enter a number btw. 1 and {len(TEXTS)} to select: "
        volba = input(vyzva).strip()

        for cislo, text in enumerate(TEXTS, start=1):
            if volba.lstrip("0") == str(cislo):
                vybrany_text = text
                break
        else:
            print("Neplatná volba textu.")

if vybrany_text is not None:
    slova = vybrany_text.split()
    velky_zacatek = 0
    velka_pismena = 0
    mala_pismena = 0
    pocet_cisel = 0
    soucet_cisel = 0
    cetnosti = {}

    for slovo in slova:
        slovo = slovo.strip(".,!?;:\"'()[]")
        delka = len(slovo)
        cetnosti[delka] = cetnosti.get(delka, 0) + 1

        if slovo.istitle():
            velky_zacatek += 1
        if slovo.isupper():
            velka_pismena += 1
        if slovo.islower():
            mala_pismena += 1
        if slovo.isdecimal():
            pocet_cisel += 1
            soucet_cisel += int(slovo)

    print(oddelovac)
    print(f"There are {len(slova)} words in the selected text.")
    print(f"There are {velky_zacatek} titlecase words.")
    print(f"There are {velka_pismena} uppercase words.")
    print(f"There are {mala_pismena} lowercase words.")
    print(f"There are {pocet_cisel} numeric strings.")
    print(f"The sum of all the numbers {soucet_cisel}")

    print(oddelovac)
    print("LEN|  OCCURRENCES  |NR.")
    print(oddelovac)
    delky = list(cetnosti)
    delky.sort()
    for delka in delky:
        pocet = cetnosti[delka]
        popisek = str(delka).rjust(3)
        sloupec = ("*" * pocet).ljust(20)
        print(f"{popisek}|{sloupec}|{pocet}")
