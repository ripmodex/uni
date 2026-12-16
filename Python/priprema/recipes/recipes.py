recipes =[]
ingredients = []

def load_recipes(filename="recipes.txt"):
    global recipes
    recipes = []
    with open(filename, "r", encoding="utf-8") as file: # kell encoding is
        for line in file:
            line = line.strip()
            if line == "":
                continue
            tmp = line.split("|")
            food = {
                "id": int(tmp[0]),
                "naziv": tmp[1],
                "kategorija": tmp[2],
            }
            recipes.append(food)

def load_ingredients(filename = "ingredients.txt"):
    global ingredients
    ingredients = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            tmp = line.split("|")
            ingredient = {
                "id": int(tmp[0]),
                "naziv": tmp[1],
                "kolicina": int(tmp[2]),
                "jedinica": tmp[3],
            }
            ingredients.append(ingredient)

def is_empty(lista):
    if len(lista) == 0:
        return True
    return False

def unique_id(idd, lista):
    if is_empty(lista):
        return True
    for elem in lista:
        if elem["id"] == idd:
            return False
    return True

def check_id(lista, recip=False):
    while True:
        try:
            new = int(input("ID: "))
            if (not (unique_id(new, lista)) and recip) or new < 0:
                print("Greska, treba biti jedinstven id")
                continue
            elif (unique_id(new, lista) and not recip) or new < 0:
                print("Greska, treba da imamo ovaj id u listu")
                continue
            return new
        except ValueError:
            print("Greska, treba biti jedan broj")

def name_check(prompt ,lower=False):
    while True:
        name = input(f"{prompt}:")
        if not (name[0].isalpha() and name[0].isupper()) and not lower:
            print(f"Greska. {prompt} treba pocinje sa VELIKIM slovo")
            continue
        elif name[0].isalpha() and name[0].isupper() and not lower:
            return name
        elif lower and not (name[0].isalpha() and name[0].islower()):
            print(f"Greska. {prompt} treba pocinje sa malim slovo")
            continue
        elif lower and name[0].isalpha() and name[0].islower():
            return name

def number_check():
    global ingredients
    while True:
        try:
            new = int(input("Kolicina: "))
            if new < 0:
                print("Greska. Kolicina treba biti nenegativan broj.")
                continue
            return new
        except ValueError:
            print("Greska. Kolicina treba biti ceo broj.")

def unos_recipes():
    global recipes
    print("***** Unos recept *****")
    recipe = {
        "id": check_id(recipes, True),
        "naziv": name_check("Naziv"),
        "kategorija": name_check("Kategorija"),
    }
    recipes.append(recipe)

def unos_ingredients():
    global ingredients
    print("***** Unos ingredients *****")
    ingredient = {
        "id": check_id(recipes),
        "naziv": name_check("Naziv"),
        "kolicina": number_check(),
        "jedinica": name_check("Jedinica", True)
    }
    ingredients.append(ingredient)

def print_header(header):
    print(header)
    print("=" * len(header))

recept_header = f"{"ID":<4}{"Naziv":<25}{"Kategorija":<15}"
ingredients_header = f"{"ID":<4}{"Naziv":<25}{"Kolicina":<10}{"Jedinica":<6}"

def print_recipes():
    global recipes
    print_header(recept_header)
    if is_empty(recipes):
        return
    for elem in recipes:
        print(f"{elem["id"]:<4}{elem["naziv"]:<20}{elem["kategorija"]:<20}")

def print_ingredients():
    global ingredients
    print_header(ingredients_header)
    if is_empty(ingredients):
        return
    for elem in ingredients:
        print(f"{elem["id"]:<4}{elem["naziv"]:<25}{elem["kolicina"]:<10}{elem["jedinica"]:<6}")

def get_ind():
    global recipes
    while True:
        idd = check_id(recipes)
        for i in range(len(recipes)):
            if recipes[i]["id"] == idd:
                return i

def get_ind_name():
    while True:
        idd = check_id(recipes)
        name = name_check("Naziv")
        for i in range(len(ingredients)):
            if (ingredients[i]["id"] == idd) and (ingredients[i]["naziv"] == name):
                return i

def change_by_id(recept=False):
    global recipes, ingredients
    if is_empty(recipes) and recept:
        print("Prazan je recepti")
        return
    elif is_empty(ingredients) and not recept:
        print("Prazan je sastojci")
        return
    if recept:
        ind = get_ind()
        recipes[ind]["naziv"] = name_check("Naziv")
        recipes[ind]["kategorija"] = name_check("Kategorija")
        return
    else:
       ind = get_ind_name()
       ingredients[ind]["kolicina"] = number_check()
       ingredients[ind]["jedinica"] = name_check("Jedinica", True)
       return

def delete_recipe():
    global recipes
    if is_empty(recipes):
        print("Prazan je recepti")
        return
    ind = get_ind()
    delete_ingredients(ind, True)
    del recipes[ind]

def delete_ingredients(rec=0, recept=False):
    global ingredients
    if is_empty(recipes):
        print("Prazan je sastojci")
        return
    if not recept:
        ind = get_ind_name()
        del ingredients[ind]
    elif recept:
        idd = recipes[rec]["id"]        # receptek kozul kell az id nem az ingredientsbol
        ingredients = [elem for elem in ingredients if elem["id"] != idd]

def recept_by_category():
    global recipes
    if is_empty(recipes):
        print("Prazan je recepti")
        return
    category = name_check("Kategorija")
    print(f"***** Sve recepti po {category} *****")
    print_header(recept_header)
    for elem in recipes:
        if elem["kategorija"] == category:
            print(f"{elem["id"]:<4}{elem["naziv"]:<20}{elem["kategorija"]:<20}")

def sve_ingredients_by_recept():
    global recipes, ingredients
    if is_empty(recipes) or is_empty(ingredients):
        print("Prazan je recepti/sastojci")
        return
    summa = [0] * len(recipes)      # annyi nulla ahany recept is van
    for i in range(len(ingredients)):
        ind = ingredients[i]["id"] - 1
        summa[ind] += 1
    for i in range(len(summa)):
        print(f"{recipes[i]["naziv"]}: {summa[i]}komad")

def save_recipies(filename="recipes.txt"):
    global recipes
    with open(filename, "w", encoding="utf-8") as file:     # ki maradt az encoding "utf-8"
        for elem in recipes:
            txt = f"{elem["id"]}|{elem["naziv"]}|{elem["kategorija"]}\n"    # ne hagy ki az elvalasztot |
            file.write(txt)

def save_ingredients(filename="ingredients.txt"):
    global ingredients
    ingredients.sort(key=lambda x: (x["id"], x["naziv"]))
    with open(filename, "w", encoding="utf-8") as file:     # megint ki maradt az encoding="utf-8"
        for elem in ingredients:
            txt = f"{elem["id"]}|{elem["naziv"]}|{elem["kolicina"]}|{elem["jedinica"]}\n"    # itt se hagyd ki az elvalasztot |
            file.write(txt)

def menu():
    load_recipes()
    load_ingredients()
    while True:
        ans = input("""
        1) Unos recepti
        2) Unos sastojci
        3) Prikaz sve recepta
        4) Prikaz sve sastojci
        5) Izmena recepta
        6) Izmena sastojci
        7) Brisanje recepta
        8) Brisanje sastojka 
        9) Sve recepte po kategorija
        10) Ukupan broj sastojci po receptu
        X) Exit (sacuvamo podaci)
        >>""")

        match ans:
            case "x"|"X":
                save_recipies()
                save_ingredients()
                return
            case "1":
                unos_recipes()
            case "2":
                unos_ingredients()
            case "3":
                print_recipes()
            case "4":
                print_ingredients()
            case "5":
                change_by_id(True)
            case "6":
                change_by_id()
            case "7":
                delete_recipe()
            case "8":
                delete_ingredients()
            case "9":
                recept_by_category()
            case "10":
                sve_ingredients_by_recept()
            case _ :
                print("Greska, nemamo ovaj input")


if __name__ == "__main__":
    menu()

# nem tokeletes de van meg min javitani es megvan mit kell kovinek csinalni, ugy konnyebb lesz ha igazabol nem probalod azt csinalni mindenhol hogy minden egyes dologra
# irsz egy uj fuggvenyt, hanem csak akkor ha nagyon kiadja es amikor mar tenyleg sokadjara irod le es van ra egy gyors opciod hogy lecsereld, emigy nem eri baszkodni
# vele mert veges az ido es inkabb egy szintig jol mukodo program legyen es ha van idod meg akkor nyomhatod csak legyen valami alap
# szoval akkor minden menu opciora kell csinalnod egy fuggvenyt es azon belul meg dolgozol ahogy a legjobb, es ha van valami akkor megcsinalod, de ne komplikald tul
# gazdalkodj az idovel es gondolkodj helyesen es minden rendben lesz majd