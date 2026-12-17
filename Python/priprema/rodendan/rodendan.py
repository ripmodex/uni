import datetime as date
from datetime import timedelta

rodendani = []

def read_rodendani(filename="rodendani.txt"):
    global rodendani
    rodendani = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            tmp = line.split("|")
            datum = date.datetime.strptime(tmp[1], "%d.%m.%Y")  # string -> parse -> time
            rodendan = {
                "ime": tmp[0],
                "date": datum,
                "podsetnik": tmp[2],
            }
            rodendani.append(rodendan)

def unos_ime():
    while True:
        ime = input("Ime:")
        if not ime.istitle():
            print("Ime Prezime, treba da pocinje sa velikim slovom")
            continue
        return ime

def unos_datum():
    while True:
        try:
            datum = input("Datum (dd.mm.GGGG): ")
            datum = date.datetime.strptime(datum,"%d.%m.%Y")
            return datum
        except ValueError:
            print("Greka. Treba biti u tacan obliku, dan.mesec.Godina")

def unos_podsetnik():
    while True:
        podsetnik = input("Podsetnik (Da/Ne):")
        match podsetnik:
            case "Da"|"da":
                return "True"
            case "Ne"|"ne":
                return "False"
            case _ :
                print("Greska. Nemamo ovaj opciju, samo Da ili Ne")

def unos_rodendani():
    global rodendani
    rodendan = {
        "ime": unos_ime(),
        "date": unos_datum(),
        "podsetnik": unos_podsetnik(),
    }
    rodendani.append(rodendan)

rodendan_header = f"{"Ime":<30}{"Datum":<12}{"Podsetnik":<6}"

def print_header(header):
    print(header)
    print("="*len(header))

def is_empty(lista):
    if len(lista) == 0:
        return True
    return False

def search_rodendani():
    global rodendani
    if is_empty(rodendani):
        print("Prazan je, nemamo rodendani")
        return
    while True:
        ans = input("""
        ***** Pretrag *****
        1) Pretrag po Ime (ceo)
        2) Pretrag po Datum
        3) Pretrag po Podsetnik
        >>""")

        matches = []
        match ans:
            case "1":
                ime = unos_ime()
                for elem in rodendani:
                    if elem["ime"] == ime:
                        matches.append(elem)
                list_print_rodendan(matches)
                return
            case "2":
                datum = unos_datum()
                for elem in rodendani:
                    if elem["date"] == datum:
                        matches.append(elem)
                list_print_rodendan(matches)
                return
            case "3":
                podsetnik = unos_podsetnik()
                for elem in rodendani:
                    if elem["podsetnik"] == podsetnik:
                        matches.append(elem)
                list_print_rodendan(matches)
                return
            case _:
                print("Greska. Nemamo ovaj opciju")
                continue

def print_rodendan_by_name():
    global rodendani
    if is_empty(rodendani):
        print("Prazan je rodendani")
        return
    ime = unos_ime()
    print_header(rodendan_header)
    for elem in rodendani:
        if not (elem["ime"].find(ime) == -1):
            print(f"{elem["ime"]:<30}{elem["date"].strftime("%d.%m.%Y"):<12}{str(elem["podsetnik"]):<6}")

def list_print_rodendan(lista):
    if is_empty(lista):
        print("Prazan je rodendani")
        return
    header = f"{"ID":<5}{"Ime":<30}{"Datum":<12}{"Podsetnik":<6}"
    print_header(header)
    for i in range(len(lista)):
        ind = f"{i+1})"
        print(f"{ind:<5}{lista[i]["ime"]:<30}{lista[i]["date"].strftime("%d.%m.%Y"):<12}{str(lista[i]["podsetnik"]):<6}")

def change_rodendan():
    global rodendani
    list_print_rodendan(rodendani)
    try:
        ind = int(input("Odaberi jedan: "))
        if ind > len(rodendani) or ind <= 0:
            raise IndexError(f"Pogresan index => {len(rodendani)} >= ind >= 1")
        rodendani[ind-1]["date"] = unos_datum()
        rodendani[ind-1]["podsetnik"] = unos_podsetnik()
    except ValueError:
        print("Treba biti jedan ceo broj")
    except IndexError as e:
        print(e)

def delete_rodendan():
    global rodendani
    list_print_rodendan(rodendani)
    try:
        ind = int(input("Odaberi jedan: "))
        if ind > len(rodendani) or ind <= 0:
            raise IndexError(f"Pogresan index => {len(rodendani)} >= ind >= 1")
        del rodendani[ind-1]
    except ValueError:
        print("Treba biti jedan ceo broj")
    except IndexError as e:
        print(e)

def future_period():
    global rodendani
    if is_empty(rodendani):
        print("Prazan je rodendani")
        return
    while True:
        ans = input("""
        ***** Sledeci period *****
        1) 3 dana
        2) 7 dana
        3) 30 dana
        >>""")

        match ans:
            case "1":
                ans = 3
                break
            case "2":
                ans = 7
                break
            case "3":
                ans = 30
                break
            case _ :
                print("Greska. Nemamo ovaj opcija")
                continue

    danas = date.date.today()   # ez a mai datuomot adja vissza es nem adja melle az orat
    futurn = danas + timedelta(days=int(ans))    # hozzaadunk egy n-szamot a timedelta-val
    print_header(rodendan_header)
    for elem in rodendani:
        rod = elem["date"].date()
        kovetkezo = rod.replace(year=danas.year)    # meg nezzuk hogy a szulinap az idei evben volt-e mar vagy nem
        if kovetkezo < danas:                       # es ha volt mar akkor adunk ra egy evet, hogy akkor lehet az ev elejen van es fasza
            kovetkezo = kovetkezo.replace(year=danas.year+1)

        if danas <= kovetkezo <= futurn :   # itt nezzuk meg hogy matol nagyobb v egyenlo es a jovotol ez a datum
            print(f"{elem["ime"]:<30}{elem["date"].strftime("%d.%m.%Y"):<12}{str(elem["podsetnik"]):<6}")

def danas_rodendan():
    global rodendani
    if is_empty(rodendani):
        print("Prazan je rodendani")
        return
    danas = date.date.today()
    print_header(rodendan_header)
    for elem in rodendani:
        if elem["date"].month == danas.month and elem["date"].day == danas.day:
            print(f"{elem["ime"]:<30}{elem["date"].strftime("%d.%m.%Y"):<12}{str(elem["podsetnik"]):<6}")
            # kell string -> format -> time
            # meg kell az elem ele string hogy True-t irjon ki es ne szamot

def save_rodendani(filename="rodendani.txt"):
    global rodendani
    with open(filename, "w", encoding="utf-8") as file:
        for elem in rodendani:
            txt = f"{elem["ime"]}|{elem["date"].strftime("%d.%m.%Y")}|{elem["podsetnik"]}\n"
            file.write(txt)

def menu_rodendani():
    read_rodendani()
    while True:
        ans = input("""
        1) Unos rodendani
        2) Pretrag rodendani
        3) Pretrag rodendani (ne treba ceo ime)
        4) Izmena rodendani
        5) Brisanje rodendani
        6) Sledeci periodi rodendani
        7) Danasnji rodendan
        8) Ispisati sve rodendani
        X) Exit (cuvamo podaci)
        >>""")

        match ans:
            case "x"|"X":
                save_rodendani()
                return
            case "1":
                unos_rodendani()
            case "2":
                search_rodendani()
            case "3":
                print_rodendan_by_name()
            case "4":
                change_rodendan()
            case "5":
                delete_rodendan()
            case "6":
                future_period()
            case "7":
                danas_rodendan()
            case "8":
                list_print_rodendan(rodendani)
            case _ :
                print("Greska. Nemamo ovaj opcija")
                continue

if __name__ == "__main__":
    menu_rodendani()

# na mostmar jok, csak a sledeci periodot nem tudtad magad megcsinalni, de mostmar van rola tapasztalatod
# na meg egy ket feladatot megcsinalsz es fasza lesz, menni fog majd csak oda kell figyelned amit mondtam
# ne komplikald tul, csak akkor csinalj amiko quality of life upgrade lenne, es nagyon adja magat
# menni fog hiszed benned, nyomod Boti!!!