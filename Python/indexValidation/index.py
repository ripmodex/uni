def ime_provera(string):
    ime = input(f"{string}: ")
    while True:
        if ime[0].isalpha() and ime[0].isupper():
            return ime
        print(f"Greska. Unesite {string} u ispravnom oblik, treba biti slovo i prvi VELIKI")
        ime = input(f"{string}: ")

def index_provera():
    greska = False
    while True :
        if greska:
            print("Greska. Unesite indeks u ispravnom oblik")
        index = input(f"Index: ")
        if (not index[0:2].isalpha()) and (not index[0:2].isupper()):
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
        else:
            return index

def unos():
    print("**** Unos novog studenta ****")
    ime = ime_provera("Ime")
    prezime = ime_provera("Prezime")
    index = index_provera()


    print(ime, prezime, index)


if __name__ == '__main__':
    unos()