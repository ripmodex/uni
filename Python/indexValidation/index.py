from tabulate import tabulate

studenti = []

def read():
    global studenti
    studenti = []
    with open("studenti.txt", "r") as file:
        for line in file:
            stud = line.strip()
            if stud == "":
                continue
            stud = stud.split("|")
            student ={
                "ime": stud[0],
                "prezime": stud[1],
                "index": stud[2],
                "godina": stud[3],
            }
            studenti.append(student)

def ime_provera(string):
    greska = False
    while True:
        if greska:
            print( f"Greska. Unesite {string} u ispravnom oblik, treba biti slovo i prvi VELIKI")
        ime = input(f"{string}: ")
        if len(ime) < 1:
            greska = True
            continue
        elif ime[0].isalpha() and ime[0].isupper():
            return ime.strip()
        greska = True  # az atiras miatt kimaradt ez, figyelj oda kovinek

def unique_index(ind):
    global studenti
    if len(studenti) == 0:
        return True
    for i in range(len(studenti)):
        if ind == studenti[i]["index"]:
            return False
    return True

def index_provera(*unos):
    greska = False
    while True :
        if greska:
            print("Greska. Unesite indeks u ispravnom oblik")
        index = input("Index: ")
        if len(index)<9:
            greska = True
            continue
        elif (not index[0:2].isalpha()) or (not index[0:2].isupper()):  # mert and-el Sv - atmegy a rostan, kell or, hogyha egyik is igaz
            greska = True
            continue
        elif not index[2].isspace():
            greska = True
            continue
        elif not ((index[3].isnumeric() and index[4]=="/") or (index[3:5].isnumeric() and index[5]=="/") or (index[3:6].isnumeric() and index[6] == "/")):
            greska = True
            continue
        elif not (index[-4:].isnumeric()):      # this gives the last 4 digits with slicing, but i could use the len way, but here this is easier
            greska = True
            continue
        elif (not unique_index(index)) and unos:
            greska = True
            continue
        else:
            return index

def godina_provera():
    greska = False
    while True:
        if greska:
            print("Greska. Unesite godina studija u ispravnom oblik 1<=Godina<=5. Pokusajte ponovo.")
        try:
            godina = int(input("Godina studija: "))
        except ValueError:
            greska = True
            continue
        if not ((1 <= godina) and (godina <= 5)):
            greska = True
            continue
        return godina

def print_list_dict(stud):
    for i in range(len(stud)):
        print(f"{stud[i]["ime"]}|{stud[i]["prezime"]}|{stud[i]["index"]}|{stud[i]["godina"]}")

def print_student(stud, i):
    return f"{stud[i]["ime"]}|{stud[i]["prezime"]}|{stud[i]["index"]}|{stud[i]["godina"]}\n"

def unos():
    global studenti
    while True:
        print("***** Unos novog studenta *****")
        ime = ime_provera("Ime")
        prezime = ime_provera("Prezime")
        index = index_provera(True)     # ako unos onda True
        godina_studija = godina_provera()

        student ={
            "ime" : ime,
            "prezime" : prezime,
            "index" : index,
            "godina" : godina_studija
        }
        studenti.append(student)
        # ans = input("Da li zelis da nastavis? (Ne -> x) >>") - ne treba zbog meni
        # if ans == "x" or ans == "X":
        break   # break azert kell hogy ne vegtelensegig vigyunk be adatot

    # print_list_dict(studenti) - ne treba ovo zbog konzolni meni

def cuva():
    with open("studenti.txt", "w") as file:
        for i in range(len(studenti)):
            txt = print_student(studenti, i)
            file.write(txt)
    print("\nUspesno smo cuvali podatke")

def ispis_sve():
    global studenti
    headers = ["Ime","Prezime","Index","Godina"]
    data = []
    print("\n")
    for i in range(len(studenti)):
        dt = [studenti[i]["ime"],studenti[i]["prezime"],studenti[i]["index"],studenti[i]["godina"]]
        data.append(dt)

    print(tabulate(data, headers=headers, tablefmt="orgtbl"))

def get_specific_index(ind):
    global studenti
    for i in range(len(studenti)):
        if ind == studenti[i]["index"]:
            return i
    return -1

def ispis_index():
    global studenti
    if len(studenti) == 0:
        print("Ne mozes da odaberis nista, nemamo nista u listu. Sorry")
        return
    greska = False
    specific_ind = -1       # azert kell mert elobb tedted a breaket, es lokalis valtozonak minosulne, es igy mar nem
    print("***** Ispis podataka o studentu *****")
    while True:
        if greska:
            print("Greska. Unesti broj indeksa koji imamo u listu.")
        ind = index_provera()   # nezd meg miert irja ki mindig a hibat nagy valoszinusseggel a unique_indexel van problema
        if unique_index(ind):
            greska = True
            continue

        specific_ind = get_specific_index(ind)
        if specific_ind == -1:
            greska = True
            continue
        break

    headers = ["Ime","Prezime","Index","Godina"]
    row = [studenti[specific_ind]["ime"],studenti[specific_ind]["prezime"],studenti[specific_ind]["index"],studenti[specific_ind]["godina"]]
    # vagy itt kell lista jel, vagy felette amikor deklaralod, akkor kell dupla [[]]
    print("\n")
    print(tabulate([row], headers=headers, tablefmt="orgtbl"))

def delete_element(ind):
    global studenti
    temp = studenti[ind]
    studenti[ind] = studenti[-1]
    studenti[-1] = temp
    del studenti[-1]

def brisi():
    global studenti
    if len(studenti) == 0:      # nincs ertelme hogy ureset toroljuk, ki maradt
        return
    greska = False
    print("***** Brisanje studenta *****")
    while True:
        if greska:
            print("Greska. Unesite index ponovo, nemamo ovaj u listu")
        ind = index_provera()
        if unique_index(ind):
            greska = True
            continue

        delete_ind = get_specific_index(ind)
        if delete_ind == -1:
            greska = True
            continue
        delete_element(delete_ind)
        print(f"Student sa brojem indeksa {ind} je uspešno obrisan.\n")
        return

def novi_podataka(i):
    global studenti
    studenti[i].update({
        "ime": ime_provera("Ime"),
        "prezime": ime_provera("Prezime"),
        "godina": godina_provera(),
    })

def izmena():
    global studenti
    if len(studenti) == 0:      # nincs ertelme hogy ureset toroljuk, ki maradt
        return
    greska = False
    ind = ""
    print("***** Izmena studenta *****")
    while True:
        if greska:
            print("Greska. Pokusaj ponovo.")
        ind = index_provera()

        if unique_index(ind):
            greska = True
            continue
        index = get_specific_index(ind)
        novi_podataka(index)
        print(f"Student sa brojem indeksa {ind} je uspešno izmenjen.")
        return

def menu():
    while True:
        ans = input("""
        ***** Menu *****
        1) Unos podataka
        2) Ispisi sve studenti
        3) Ispisi jedan studenta po indeksu
        4) Brisi jedan studenta po indeksu
        5) Izmena podaci jedan studenta po indeksu
        X) Izlazak programa (Cuvamo podaci)
        ----------------------------------------------
        >>""")

        match ans:
            case "1":
                unos()
            case "2":
                ispis_sve()
            case "3":
                ispis_index()
            case "4":
                brisi()
            case "5":
                izmena()
            case "x"|"X":
                cuva()
                print("\nUspesno smo izasli iz programa.")
                return
            case _:
                print("Pogresan input, nemamo ovaj opcio.")

if __name__ == '__main__':
    # na kovinek atgondolhatod hogy van e ertelme annak ha egyszer belepsz akkor ki is tudjal lepni, de ebben nem vagyok biztos hogy kell
    # mert kolokvijumon sem lesz tul sok idod es lehet erre nem nagyon kell kiterni feltetlenul
    # jol erezted, hogy a file beolvasas hianyzik, mert sok munkat sporolna, es kell is, csak nem ertelmezted jol
    # ucitavanje = beolvasas, majd ezt implementald es akkor kesz lesz

    read()
    menu()
