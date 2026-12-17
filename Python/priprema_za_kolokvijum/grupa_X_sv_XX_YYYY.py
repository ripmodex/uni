import datetime as date

trening = []

def read_trening(filename="treninzi.txt"):
    global trening
    trening = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            tmp = line.split("|")
            tren = {
                "ime": tmp[0],
                "datum": date.datetime.strptime(str(tmp[1]), "%d.%m.%Y."),
                "vrsta": tmp[2],
                "min": int(tmp[3]),
                "kcal": float(tmp[4]),
            }
            trening.append(tren)

def unos_ime(prompt=""):
    name = input(f"Unesite {prompt}: ")
    return name


def unos_datum():
    global trening
    while True:
        try:
            datum = input("Unosite datume treninga (dd.MM.yyyy): ")
            datum = date.datetime.strptime(datum, "%d.%m.%Y.")  # lemaradt a vegerol egy . PONT
            # ellenorini kell hogy max ketto lehet csak egy nap, kesobb
            return datum
        except ValueError:
            print("Greska, datume treba biti u dd.MM.yyyy oblik")

def unos_number():
    while True:
        try:
            number = int(input("Unesite trajanje (min):"))
            return number
        except ValueError:
            print("Greska, trebam jedan ceo broj")

def unos_float():
    while True:
        try:
            floaty = float(input("Unesite potrosne kcal: "))    # okos toni elfelejteted a floatot oda irni input ele xd
            return floaty
        except ValueError:
            print("Treba biti jedan float number npr. 1.2")

def unos_trening():
    global trening
    tren = {
        "ime": unos_ime("ime i prezime"),
        "datum": unos_datum(),
        "vrsta": unos_ime("vrsta"),
        "min": unos_number(),
        "kcal": unos_float(),
    }
    trening.append(tren)

def save_trening(lista, filename="treninzi.txt"):
    with open(filename, "w", encoding="utf-8") as file:
        for elem in lista:
            txt = f"{elem["ime"]}|{elem["datum"].strftime("%d.%m.%Y.")}|{elem["vrsta"]}|{elem["min"]}|{elem["kcal"]}\n"
            file.write(txt)

trening_header = f"{"Clan":<20}{"Datum":<14}{"Vrsta":<10}{"Min":>8}{"Kcal":>10}"

def print_header(header):
    print(header)
    print("="*len(header))

def print_list():
    global trening
    print_header(trening_header)
    for elem in trening:
        print(f"{elem["ime"].capitalize():<20}{elem["datum"].strftime("%d.%m.%Y."):<14}{elem["vrsta"].capitalize():<10}{elem["min"]:>8}{elem["kcal"]:>10.1f}")

def statistika_clan():
    global trening
    ime = unos_ime()
    van = False
    counter = 0
    sum_min = 0
    sum_kcal = 0
    for elem in trening:
        if elem["ime"].lower() == ime.lower():
            van = True
            counter += 1
            sum_min += elem["min"]
            sum_kcal += elem["kcal"]
    if not van:
        print("Nemamo ovaj clan")
        return
    print(f"""
    Broj treninga: {counter}
    Ukupno vreme: {sum_min//60} h {sum_min-(sum_min//60)*60} min
    Prosecno kcal: {sum_kcal/counter}
    """)

def pretrag():
    global trening
    mesec = 0
    while True:
        try:
            mesec = int(input("Uneti mesec: "))
            if not 1 <= mesec <=12:
                raise IndexError("Greska, 1 <= mesec <= 12")
            break
        except ValueError:
            print("Greska, mesec treba biti celo broj")
            continue
        except IndexError as e:
            print(e)
    vrsta = unos_ime("vrsta")
    matches = sorted(set([elem["ime"] for elem in trening if (elem["datum"].month == mesec and elem["vrsta"].lower() == vrsta.lower())]))
    # trening = matches -> kell meg ez, de most nem akkartam hogy elmenjenek a kezdo adatok

    # sorted az abc sorrend miatt, set azert hogy mindenbol egy legyen - halmaz/skup
    print("Clanovi")
    print("="*10)
    for elem in matches:
        print (elem)

def delete():
    global trening
    minut = unos_number()
    matches = [elem for elem in trening if elem["min"] >= minut]
    print(f"Obrisan je {len(trening) - len(matches)} treninga")
    save_trening(matches, "test.txt")

def meni():
    read_trening()
    while True:
        print("\n===== Meni =====")
        print("1. Unos novog treninga")
        print("2. Ispis svih treninga")
        print("3. Statistika člana")
        print("4. Pretraga po mesecu i vrsti treninga")
        print("5. Brisanje kratkih treninga")
        print("x. Izlaz")

        izbor = input("Izaberite opciju: ")

        if izbor == "1":
            unos_trening()
        elif izbor == "2":
            print_list()
        elif izbor == "3":
            statistika_clan()
        elif izbor == "4":
            pretrag()
        elif izbor == "5":
            delete()
        elif izbor.lower() == "x":
            save_trening(trening, "test.txt")
            print("Izlaz iz programa.")
            break
        else:
            print("Nevažeći unos, pokušajte ponovo.")


if __name__ == "__main__":
    meni()
