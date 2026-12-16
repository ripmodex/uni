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
                "podsetnik": bool(tmp[2]),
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
                return True
            case "Ne"|"ne":
                return False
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
        return []
    while True:
        ans = input("""
        ***** Pretrag *****
        1) Pretrag po Ime
        2) Pretrag po Datum
        3) Pretrag po Podsetnik
        >>""")

        matches = []
        match ans:
            case "1":
                ime = unos_ime()
                print_header(rodendan_header)
                for elem in rodendani:
                    if elem["ime"] == ime:
                        matches.append(elem)
                        print(f"{elem["ime"]:<30}{elem["date"]:<12}{elem["podsetnik"]:<6}")
                return matches
            case "2":
                datum = unos_datum()
                print_header(rodendan_header)
                for elem in rodendani:
                    if elem["datum"] == datum:
                        matches.append(elem)
                        print(f"{elem["ime"]:<30}{elem["date"]:<12}{elem["podsetnik"]:<6}")
                return matches
            case "3":
                podsetnik = unos_podsetnik()
                print_header(rodendan_header)
                for elem in rodendani:
                    if elem["podsetnik"] == podsetnik:
                        matches.append(elem)
                        print(f"{elem["ime"]:<30}{elem["date"]:<12}{elem["podsetnik"]:<6}")
                return matches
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
            print(f"{elem["ime"]:<30}{elem["date"]:<12}{elem["podsetnik"]:<6}")

def list_print_rodendan():
    global rodendani
    if is_empty(rodendani):
        print("Prazan je rodendani")
        return
    print_header(rodendan_header)
    for i in range(len(rodendani)):
        print(f"{i+1}) {rodendani[i]["ime"]:<30}{rodendani[i]["date"]:<12}{rodendani[i]["podsetnik"]:<6}")

def change_rodendan():
    global rodendani
    list_print_rodendan()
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
    list_print_rodendan()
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
        try:
            ans = int(input("Koliko dana zelis da vidis: "))
            break
        except ValueError:
            print("Treba biti jedan ceo broj")
    danas = date.datetime.now()
    futurn = danas + timedelta(days=ans)    # hozzaadunk egy n-szamot a timedelta-val
    print_header(rodendan_header)
    for elem in rodendani:
        if elem["date"] <= futurn:
            print(f"{elem["ime"]:<30}{elem["date"]:<12}{elem["podsetnik"]:<6}")

def danas_rodendan():
    global rodendani
    if is_empty(rodendani):
        print("Prazan je rodendani")
        return
    danas = date.datetime.now()
    print_header(rodendan_header)
    for elem in rodendani:
        if elem["date"] == danas:
            print(f"{elem["ime"]:<30}{elem["date"]:<12}{elem["podsetnik"]:<6}")

def save_rodendani(filename="rodendani.txt"):
    global rodendani
    with open(filename, "w", encoding="utf-8") as file:
        for elem in rodendani:
            txt = f"{elem["ime"]}|{elem["date"]}|{elem["podsetnik"]}\n"
            file.write(txt)

def menu_rodendani():
    read_rodendani()
    while True:
        ans = input("""
        1) Unos rodendani
        2) Pretrag rodendani
        3) Ispisati sve rodendani
        4) Izmena rodendani
        5) Brisanje rodendani
        6) Sledeci periodi rodendani
        7) Danasnji rodendan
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
            case _ :
                print("Greska. Nemamo ovaj opcija")
                continue


if __name__ == "__main__":
    menu_rodendani()

# a kiirasok mind gatyak lehet nem kellett volna formatalni, majd azt nezd at, meg sok helyen nem felel meg az adat mentese
# pl amikor mented vissza fileba a datumot elvileg stringkent kell visszaadni, meg a booleannal is valamit kezdj
# lehet az is siman csak a format miatt ilyen, mindegy ez mar kiiras, igazabol nem kell mindig formatalni akkor is amikor nem kell