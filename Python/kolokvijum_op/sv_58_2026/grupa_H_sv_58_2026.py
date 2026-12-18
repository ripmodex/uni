import datetime as date

workers = []

def read_workers(filename="kadrovska.txt"):
    global workers
    workers = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            tmp = line.split("|")
            worker = {
                "ime": tmp[0],
                "prezime": tmp[1],
                "pocetak": date.datetime.strptime(tmp[2], "%H:%M"),
                "kraj": date.datetime.strptime(tmp[3], "%H:%M"),
                "lokacija": tmp[4],
            }
            workers.append(worker)

def unos_ime(prompt):
    while True:
        ime = input(f"{prompt}: ")
        if ime == "":
            print("Greska. Nemoze prazan")
            continue
        return ime.strip()

def unos_time(prompt):
    while True:
        try:
            time = input(f"{prompt}: ")
            time = time.split(":")
            time = date.time(hour=int(time[0]), minute=int(time[1]))
            return time
        except ValueError:
            print("Greska. Nemoze prazan")

def unos_workers():
    global workers
    worker = {
        "ime": unos_ime("Ime"),
        "prezime": unos_ime("Prezime"),
        "pocetak": unos_time("Pocetak rada"),
        "kraj": unos_time("Kraj rada"),
        "lokacija": unos_ime("Lokacija"),
    }
    workers.append(worker)

def print_late():
    global workers
    vreme = unos_time("Vreme")
    header = f"{"Ime":<10}{"Prezime":<10}"
    print(header)
    print("=" * len(header))
    for elem in workers:
        if elem["pocetak"].hour == vreme.hour:
            if elem["pocetak"].minute > vreme.minute:
                print(f"{elem["ime"]:<10}{elem["prezime"]:<10}")
        elif elem["pocetak"].hour > vreme.hour:
            print(f"{elem["ime"]:<10}{elem["prezime"]:<10}")

def work_done_week():
    global workers
    ime = unos_ime("Ime")
    prezime = unos_ime("Prezime")
    found = False
    counter = 0
    for elem in workers:
        if elem["ime"] == ime and elem["prezime"] == prezime:
            counter += 1
            found = True
    if found:
        print(f"{ime} {prezime} bilo/a {counter} puta na posla")
    else:
        print(f"{ime} {prezime} nije bilo/a na posla")

def pretrag_lokacija():
    global workers
    print("=== Pretraga po lokacijama ===")
    lokacija = unos_ime("Lokacija")

    #matches = list(set([elem["ime"] for elem in workers if elem["lokacija"] == lokacija]))
    matches = []
    for elem in workers:
        if elem["lokacija"] == lokacija:
            name = f"{elem["ime"]} {elem["prezime"]}"
            matches.append(name)
    header = f"{"Radnici":<20}"
    matches = list(set(matches))
    print(header)
    print("=" * len(header))
    for i in matches:
        print(i)

def save_workers(filename="kadrovska.txt"):
    global workers
    with open(filename, "w", encoding="utf-8") as file:
        for elem in workers:
            txt = f"{elem["ime"]}|{elem["prezime"]}|{elem["pocetak"].strftime("%H:%M")}|{elem["kraj"].strftime("%H:%M")}|{elem["lokacija"]}\n"
            file.write(txt)

def menu():
    read_workers()
    while True:
        print("\n===== Meni =====")
        print("1. Unos podataka o radnom vremenu")
        print("2. Ispis svih kašnjenja")
        print("3. Izračunaj prisustvo (ukupnan broj dolazaka) radnika")
        print("4. Pretraga i ispis po lokaciji")
        print("x. Izlaz")

        choice = input("Izaberite opciju: ")

        if choice == "1":
            unos_workers()
        elif choice == "2":
            print_late()
        elif choice == "3":
            work_done_week()
        elif choice == "4":
            pretrag_lokacija()
        elif choice.lower() == "x":
            save_workers()
            print("Izlaz iz programa.")
            break
        else:
            print("Nevažeći unos, pokušajte ponovo.")


if __name__ == "__main__":
    menu()