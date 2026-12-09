from tabulate import tabulate

studenti = []

def ime_provera(string):
    ime = input(f"{string}: ")
    while True:
        if ime[0].isalpha() and ime[0].isupper():
            return ime.strip()
        print(f"Greska. Unesite {string} u ispravnom oblik, treba biti slovo i prvi VELIKI")
        ime = input(f"{string}: ")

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
        elif (not index[0:2].isalpha()) and (not index[0:2].isupper()):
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
        ans = input("Da li zelis da nastavis? (Ne -> x) >>")
        if ans == "x" or ans == "X":
            break

    print_list_dict(studenti)

def cuva():
    with open("studenti.txt", "w") as file:
        for i in range(len(studenti)):
            txt = print_student(studenti, i)
            file.write(txt)

def ispis_sve():
    global studenti
    headers = ["Ime","Prezime","Index","Godina"]
    data = []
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
    print(tabulate([row], headers=headers, tablefmt="orgtbl"))

def delete_element(ind):
    global studenti
    temp = studenti[ind]
    studenti[ind] = studenti[-1]
    studenti[-1] = temp
    del studenti[-1]

def brisi():
    global studenti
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
        print(f"Student sa brojem indeksa {ind} je uspešno obrisan.")
        break

if __name__ == '__main__':
    # na kovinek atgondolhatod hogy van e ertelme annak ha egyszer belepsz akkor ki is tudjal lepni, de ebben nem vagyok biztos hogy kell
    # mert kolokvijumon sem lesz tul sok idod es lehet erre nem nagyon kell kiterni feltetlenul
    unos()
    ispis_sve()
    ispis_index()
    brisi()
    ispis_sve()
    ispis_index()
    cuva()
