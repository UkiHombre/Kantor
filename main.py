import requests
import time

users_acces = {
    "Admin": "admin12345",
    "SmoothOperator": "Love for sale"
}

stan_kasy = {
    "PLN": 5000,
    "USD": 1000,
    "EUR": 3130.32,
}


def aktualizacja_cennika():
    url = "https://api.exchangerate-api.com/v4/latest/PLN"
    response = requests.get(url)
    data = response.json()

    kurs_usd_raw = 1 / data["rates"]["USD"]
    kurs_eur_raw = 1 / data["rates"]["EUR"]

    nowy_cennik = {
        "USD": {
            "kupno": round(kurs_usd_raw - 0.05, 2),
            "sprzedaz": round(kurs_usd_raw + 0.05, 2),
        },
        "EUR": {
            "kupno": round(kurs_eur_raw - 0.05, 2),
            "sprzedaz": round(kurs_eur_raw + 0.05, 2),
        }
    }

    return nowy_cennik

def logowanie(user_acces):
    login = input("Podaj login: ")
    password = input("Podaj password: ")

    if login in users_acces:
        if password == users_acces[login]:
            print("Login ok")
            return True
        else:
            print("Hasło niepoprawne.")
            return False
    else:
        print("Uzytkownik nie istnieje")
        return False

def kup_od_klienta(ilosc_waluty, waluta):
    if waluta not in cennik:
        print(f"Brak takiej waluty [{waluta}] w kasie")
    kurs = cennik[waluta]["kupno"]

    ile_pln_oddac = ilosc_waluty * kurs
    if  ile_pln_oddac > stan_kasy["PLN"]:
        print("Niewystarczająca ilość gotówki")
    else:
        stan_kasy[waluta] += ilosc_waluty
        stan_kasy["PLN"] -= ile_pln_oddac

def sprzedaj_klientowi(ilosc_waluty, waluta):

    kurs = cennik[waluta]["sprzedaz"]

    ile_pln_pobrac = ilosc_waluty * kurs

    if ilosc_waluty > stan_kasy[waluta]:
        print(f"Niepoprawne. Mamy tylko {stan_kasy[waluta]} {waluta} w kasie.")
    else:
        stan_kasy[waluta] -= ilosc_waluty
        stan_kasy["PLN"] += ile_pln_pobrac

        print (f"Sprzedano {ilosc_waluty} {waluta}. Pobrano od klienta {ile_pln_pobrac:.2f}")





zalogowany = logowanie(users_acces)
if zalogowany:
    while True:
        cennik = aktualizacja_cennika()
        print("\n-- MENU KANTORU --")
        print("1. SPRAWDŹ STAN KASY")
        print("2.KUP WALUTĘ OD KLIENTA")
        print("3. SPRZEDAJ WALUTE")
        print("4. ZAKTUALIZUJ CENNIK")
        print("-" * 20)

        wybor = input("Wybierz opcje: ")

        if wybor == "1":
            print(f"aktualny stan kasy: {stan_kasy}")
        elif wybor == "2":
            w = input("Jaką walutę kupujemy?: ").upper()
            i = float(input("Ile?: "))
            kup_od_klienta(i, w)
        elif wybor == "3":
            w = input("Jaką wlautę sprzedajemy?: ").upper()
            i = int(input("Ile?: "))
            sprzedaj_klientowi(i, w)

        elif wybor == "4":
            aktualizacja_cennika()
            print("CENNIK ZAKTUALIZOWANY")
        else:
            break