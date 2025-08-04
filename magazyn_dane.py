import os

folder = "dane"
os.makedirs(folder, exist_ok=True)

plik_konto = os.path.join(folder, "konto.txt")
plik_magazyn = os.path.join(folder, "magazyn.txt")
plik_historia = os.path.join(folder, "historia.txt")

if os.path.exists(plik_konto):
    with open(plik_konto, "r") as f:
        konto = int(f.read().strip())
else:
    konto = 0

magazyn = {}
if os.path.exists(plik_magazyn):
    with open(plik_magazyn, "r") as f:
        for linia in f:
            czesci = linia.strip().split(",")
            if len(czesci) == 3:
                nazwa, cena, ilosc = czesci
                magazyn[nazwa] = {
                    "cena": int(cena),
                    "ilość": int(ilosc)
                }
else:
    magazyn = {
        "spodnie": {"cena": 70, "ilość": 5},
        "swetry": {"cena": 50, "ilość": 7},
        "koszulki": {"cena": 30, "ilość": 3},
        "szorty": {"cena": 40, "ilość": 4},
    }

if os.path.exists(plik_historia):
    with open(plik_historia, "r") as f:
        historia = [linia.strip() for linia in f]
else:
    historia = []

while True:
    komenda = input("Witaj, napisz 'POKAŻ' a wyświetlę dostępne opcje ").upper()
    print(f"Wpisałeś komendę: {komenda}")

    if komenda == "KONIEC":
        print("Zakończenie programu.")

        with open(plik_konto, "w") as f:
            f.write(str(konto))

        with open(plik_magazyn, "w") as f:
            for nazwa, dane in magazyn.items():
                f.write(f"{nazwa},{dane['cena']},{dane['ilość']}\n")

        with open(plik_historia, "a") as f:
            for wpis in historia:
                f.write(wpis + "\n")

        break

    elif komenda == "SALDO":
        historia.append(komenda)
        operacja = input("DODAĆ czy ODJĄĆ: ").upper()
        kwota = int(input("Kwota: "))
        if operacja == "DODAĆ":
            konto += kwota
            print(f"Stan konta wynosi: {konto}")
        elif operacja == "ODJĄĆ":
            if konto >= kwota:
                konto -= kwota
                print(f"Stan konta wynosi: {konto}")
            else:
                print("Błąd: niewystarczające środki.")

    elif komenda == "SPRZEDAŻ":
        historia.append(komenda)
        towar = input("Jaki produkt chcesz sprzedać?: ").lower()
        ilosc = int(input("Ile sztuk chcesz sprzedać? "))

        if towar in magazyn and magazyn[towar]["ilość"] >= ilosc:
            magazyn[towar]["ilość"] -= ilosc
            if magazyn[towar]["ilość"] == 0:
                del magazyn[towar]
            print(f"Sprzedano towar: '{towar}', liczba sztuk: {ilosc}")
        else:
            print(f"Brak wystarczającej liczby sztuk '{towar}', bądź nie ma go w magazynie")

    elif komenda == "ZAKUP":
        historia.append(komenda)
        zakup = input("Co chcesz dodać do magazynu?: ").lower()
        liczba_sztuk = int(input("Ile sztuk chcesz zakupić?: "))

        if zakup in magazyn:
            print(f"Produkt '{zakup}' już istnieje w magazynie.")
            zmien_cene = input("Czy chcesz zmienić cenę? (tak/nie): ").lower()
            if zmien_cene == "tak":
                nowa_cena = int(input("Podaj nową cenę: "))
                magazyn[zakup]["cena"] = nowa_cena
            magazyn[zakup]["ilość"] += liczba_sztuk
        else:
            cena = int(input("Podaj cenę nowego produktu: "))
            magazyn[zakup] = {"cena": cena, "ilość": liczba_sztuk}

        print(f"Wprowadzono towar: '{zakup}', liczba sztuk: {liczba_sztuk}, cena: {magazyn[zakup]['cena']} zł")

    elif komenda == "KONTO":
        historia.append(komenda)
        print(f"Aktualny stan konta: {konto} zł")

    elif komenda == "LISTA":
        historia.append(komenda)
        print("Oto przedmioty w magazynie wraz z ich ceną i ilością sztuk.")
        for produkt, dane in magazyn.items():
            print(f" {produkt.title()}: cena: {dane['cena']} zł, ilość: {dane['ilość']} szt.")

    elif komenda == "MAGAZYN":
        historia.append(komenda)
        stan_magazynu = input("Wybierz nazwę produktu, aby wyświetlić jego ilość: ").lower()
        if stan_magazynu in magazyn:
            ilosc = magazyn[stan_magazynu]['ilość']
            print(f"Produkt '{stan_magazynu}' - ilość w magazynie: {ilosc} szt.")
        else:
            print(f"Produkt '{stan_magazynu}' nie znajduje się w magazynie.")

    elif komenda == "PRZEGLĄD":
        historia.append(komenda)
        od = int(input("Podaj przedział od: "))
        do = int(input("Podaj przedział do: "))
        if 0 <= od <= do <= len(historia):
            print("Historia operacji:")
            for wpis in historia[od:do]:
                print(f" - {wpis}")
        else:
            print("Nieprawidłowy zakres. Historia operacji:")
            for i, wpis in enumerate(historia):
                print(f"[{i}] {wpis}")

    elif komenda == "POKAŻ":
        print("""
        Dostępne komendy:
        1. SALDO – dodanie lub odjęcie kwoty z konta.
        2. SPRZEDAŻ – sprzedaż towaru z magazynu.
        3. ZAKUP – zakup i dodanie towaru do magazynu.
        4. KONTO – wyświetlenie aktualnego stanu konta.
        5. LISTA – pełna lista towarów z cenami i ilością.
        6. MAGAZYN – ilość sztuk konkretnego produktu.
        7. PRZEGLĄD – historia operacji z możliwością zakresu.
        8. KONIEC – zakończenie programu i zapis danych.
        """)