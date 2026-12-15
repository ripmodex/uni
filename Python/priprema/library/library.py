lib = []

def is_empty():
    global lib
    if len(lib) == 0:
        print("Nemamo knjigu u biblioteku")
        return True
    return False

def read(filename="books.txt"):
    global lib
    lib = []
    with open(filename, "r") as file:
        for line in file:
            line.strip()
            if line=="":
                continue
            b = line.split("|")
            book = {
                "isbn": b[0],
                "title": b[1],
                "name": b[2],
                "lastname": b[3],
                "year": int(b[4]),
                "sold": int(b[5]),
            }
            lib.append(book)

def name_check(typ):
    global lib
    while True:
        name = input(f"{typ}: ")
        if len(name) > 0 and name[0].isupper() and name[0].isalpha(): # erdemesebb azt checkolni hogy nagyobb-e mint az es akkor az igazat add vissza, es fontos hogy AND
            return name                                               # mert nem mindegy hogy csak az egyik legyen igaz mindnek igaznak kell lennie
        print(f"Greska, {typ} treba da pocinje sa VELIKIM slovom")

def isbn_input(*unos):
    global lib
    while True:
        isbn = input("ISBN: ")
        if not (isbn.isnumeric() or int(isbn) < 0):
            print("Greska, treba biti jedan pozitivni broj")
            continue
        elif not unique_isbn(isbn) and unos:
            print("Greska, treba biti jedinstven")
            continue
        return isbn

def unique_isbn(isbn):
    global lib
    if len(lib) == 0:
        return True
    for i in range(len(lib)):
        if lib[i]["isbn"] == isbn:
            return False
    return True

def number_check(typ, min_val=0):
    global lib
    while True:     # szamoknal meg ahol van egy nagyobb value error, akkor erdemesebb try exceptet hasznalni, es nem kell a greska boolean, felesleges, meg continue
        try:
            ans = int(input(f"{typ}: "))
            if ans >= min_val:
                return ans
            print(f"{typ} treba biti veci ili jednako sa 0")
        except ValueError:
            print("Pogresan tip za unos treba biti int")

def write_new_book():
    global lib
    print("***** Unos knjige *****")
    book = {
        "isbn": isbn_input(True),
        "title": name_check("Naziv"),
        "name": name_check("Ime"),
        "lastname": name_check("Prezime"),
        "year": number_check("Godina", 1),
        "sold": number_check("Broj primeraka")
    }
    lib.append(book)

def save(filename="books.txt"):
    global lib
    with open(filename, "w") as file:
        for i in range(len(lib)):
            txt = f"{lib[i]["isbn"]}|{lib[i]["title"]}|{lib[i]["name"]}|{lib[i]["lastname"]}|{lib[i]["year"]}|{lib[i]["sold"]}\n"
            file.write(txt)
    print("Usepesno smo cuvali podaci")

def print_all():
    global lib
    if is_empty():
        return
    else:
        header = f"{"ISBN":<6}{"Title":<20}{"Name":<12}{"Last name":<20}{"Year":<10}{"Sold":<10}"
        print(header)
        print("="*len(header))
        for i in range(len(lib)):
            print(f"{lib[i]["isbn"]:<6}{lib[i]["title"]:<20}{lib[i]["name"]:<12}{lib[i]["lastname"]:<20}{lib[i]["year"]:<10}{lib[i]["sold"]:<10}")

def search_by_isbn(isbn):
    global lib
    if is_empty():
        return -1   # 0dik index van ezert inkabb itt is -1 lesz az error kod, mert lehet egyszerubb
    for i in range(len(lib)):
        if lib[i]["isbn"] == isbn:
            return i
    return -1

def search_book():
    global lib
    if is_empty():
       return

    while True:
        ans = input("""
        ***** Pretrag tipa *****
        1) Naziv knjigu
        2) Autor
        3) Godina izdanja
        >>""").strip()

        matches = []

        if ans == "1":
            title = name_check("Naziv")
            for book in lib:
                if book["title"] == title:
                    matches.append(book)
        elif ans == "2":
            ime = name_check("Ime")
            prezime = name_check("Prezime")
            for book in lib:
                if book["name"] == ime:
                    if book["lastname"] == prezime:
                        matches.append(book)
        elif ans == "3":
            godina = number_check("Godina", 1)
            for book in lib:
                if book["year"] == godina:
                    matches.append(book)
        else:
            print("Nemamo ovaj opcija")
            return

        if not matches:
            print("Nemamo rezultat na zadati kriterijum")
            return

        for book in matches:
            print(f"""
            ISBN: {book["isbn"]}
            Title: {book["title"]}
            Autor: {book["name"]} {book["lastname"]}
            Year: {book["year"]}
            Sold: {book["sold"]}
            """)
# igy a szebb, nem kell kulon fuggveny minden keresesre kifjezeten mindig, es igy szebb es konnyebb is hasznalni a for ciklust, nem mertem az elejen, de mostmar tudom
# nem kell tulkomplikalni mindig es nem mindig erdemes tobb fuggvenyt egymasba agyazni ha nem muszaj, neha jo az is ha magaba benne van es kesz nem kell kulon venni

def edit_book():
    global lib
    while True:
        isbn = isbn_input()
        if unique_isbn(isbn):
            print("Greska, nemamo ovaj ISBN")
            continue
        ind = search_by_isbn(isbn)
        if ind < 0: # fontos hogy meg van 0-ik index ezert az error -1et dobb es ha kisebb mint 0 akkor error
            print("Nemamo ovaj knjiga sa ovaj ISBN")
            continue
        lib[ind] = {
            "title": name_check("Title"),
            "name": name_check("Ime"),
            "lastname": name_check("Prezime"),
            "year": number_check("Godina", 1),
            "sold": number_check("Broj primeraka"),
        }
        return
#be kell fejezni a programot hogy ne legyen vegtelen ciklus, ezert a return kell

def delete_book():
    global lib
    while True:
        isbn = isbn_input()
        if unique_isbn(isbn):
            print("Nemamo ovaj ISBN")
            continue
        ind = search_by_isbn(isbn)
        if ind < 0: # fontos hogy 0dik index van meg, es akkor van error, ha -1, es az a feltetel kell hogy legyen
            print("Nemamo ovaj ISBN")
            continue
        del lib[ind]
        return
# kell a vegtelen ciklusnak veg, es multkor lemaradt a return

def filter_book():
    global lib
    found = []
    if is_empty():
       return
    godina = number_check("Godina", 1)
    for book in lib:
        if book["year"] >= godina:
            found.append(book)
    for book in found:
        print(f"""
        ISBN: {book["isbn"]}
        Title: {book["title"]}
        Autor: {book["name"]} {book["lastname"]}
        Year: {book["year"]}            
        Sold: {book["sold"]}
        """)

def all_sold():
    global lib
    summa = 0
    if is_empty():
        print(f"{summa} broj primeraka imamo u biblioteku")
        return summa
    for i in range(len(lib)):
        summa += lib[i]["sold"]
    print(f"{summa} broj primeraka imamo u biblioteku")
    return summa

def menu():
    while True:
        ans = input("""
        ***** Biblioteka *****
        1) Unos knjiga
        2) Sve knjige
        3) Pretrag knjiga
        4) Izmena knjiga po ISBN
        5) Brisamo knjigu po ISBN
        6) Filtranje knjigu po godina
        7) Suma broj primeraka
        X) Izlazak van programa (cuvamo podaci)
        >>""")

        match ans:
            case "x"|"X":
                save("test.txt")
                return
            case "1":
                write_new_book()
            case "2":
                print_all()
            case "3":
                search_book()
            case "4":
                edit_book()
            case "5":
                delete_book()
            case "6":
                filter_book()
            case "7":
                all_sold()
            case _:
                print("Pogresan input, nemamo ovaj opcija")
                continue

if __name__== '__main__':
    read()
    menu()