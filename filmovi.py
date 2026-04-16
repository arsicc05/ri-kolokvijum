import json
import csv
import os

FAJL = "filmovi.txt"


def ucitaj_filmove():
    filmovi = []
    if not os.path.exists(FAJL):
        return filmovi
    with open(FAJL, "r", encoding="utf-8") as f:
        for linija in f:
            linija = linija.strip()
            if not linija:
                continue
            delovi = linija.split("/")
            film = {
                "redni_broj": int(delovi[0]),
                "naziv": delovi[1],
                "zanr": delovi[2].split("_"),
                "trajanje": delovi[3],
                "glavni_glumci": delovi[4].split("_"),
                "godina": int(delovi[5]),
                "status": delovi[6],
                "ocena": int(delovi[7]) if delovi[7] != "" else None,
                "jezik": delovi[8].split("_"),
            }
            filmovi.append(film)
    return filmovi


def sacuvaj_filmove(filmovi):
    with open(FAJL, "w", encoding="utf-8") as f:
        for film in filmovi:
            zanr_str = "_".join(film["zanr"])
            glumci_str = "_".join(film["glavni_glumci"])
            jezik_str = "_".join(film["jezik"])
            ocena_str = str(film["ocena"]) if film["ocena"] is not None else ""
            linija = "/".join([
                str(film["redni_broj"]),
                film["naziv"],
                zanr_str,
                film["trajanje"],
                glumci_str,
                str(film["godina"]),
                film["status"],
                ocena_str,
                jezik_str,
            ])
            f.write(linija + "\n")


def trajanje_u_minute(trajanje_str):
    delovi = trajanje_str.split(":")
    return int(delovi[0]) * 60 + int(delovi[1])


def minute_u_trajanje(minuti):
    h = minuti // 60
    m = minuti % 60
    return f"{h:02d}:{m:02d}"


def ispis_filma(film):
    print(f"  Redni broj: {film['redni_broj']}")
    print(f"  Naziv: {film['naziv']}")
    print(f"  Zanr: {', '.join(film['zanr'])}")
    print(f"  Trajanje: {film['trajanje']}")
    print(f"  Glavni glumci: {', '.join(film['glavni_glumci'])}")
    print(f"  Godina: {film['godina']}")
    print(f"  Status: {film['status']}")
    print(f"  Ocena: {film['ocena'] if film['ocena'] is not None else 'Nema ocene'}")
    print(f"  Jezik: {', '.join(film['jezik'])}")
    print()


# 1. Dodavanje novog filma
def dodaj_film():
    filmovi = ucitaj_filmove()

    if filmovi:
        redni_broj = max(f["redni_broj"] for f in filmovi) + 1
    else:
        redni_broj = 1

    naziv = input("Unesite naziv filma: ").strip()

    zanr_unos = input("Unesite zanrove (razdvojene sa _): ").strip()
    zanrovi = zanr_unos.split("_")

    trajanje = input("Unesite trajanje (hh:mm): ").strip()

    glumci_unos = input("Unesite glavne glumce (razdvojene sa _): ").strip()
    glumci = glumci_unos.split("_")

    godina = int(input("Unesite godinu izlazenja: ").strip())

    status = ""
    while status not in ("ODGLEDANO", "PLANIRANO", "ZAPOCETO", "ODUSTAJANJE"):
        status = input("Unesite status (ODGLEDANO, PLANIRANO, ZAPOCETO, ODUSTAJANJE): ").strip().upper()

    ocena = None
    if status in ("ODGLEDANO", "ODUSTAJANJE"):
        ocena_unos = input("Unesite ocenu (1-10): ").strip()
        ocena = int(ocena_unos)
        if ocena < 1 or ocena > 10:
            print("Ocena mora biti izmedju 1 i 10.")
            return

    jezik_unos = input("Unesite jezike filma (razdvojene sa _): ").strip()
    jezici = jezik_unos.split("_")

    film = {
        "redni_broj": redni_broj,
        "naziv": naziv,
        "zanr": zanrovi,
        "trajanje": trajanje,
        "glavni_glumci": glumci,
        "godina": godina,
        "status": status,
        "ocena": ocena,
        "jezik": jezici,
    }

    filmovi.append(film)
    sacuvaj_filmove(filmovi)
    print(f"Film '{naziv}' je uspesno dodat sa rednim brojem {redni_broj}.")


# 2. Brisanje filma po rednom broju
def obrisi_film():
    filmovi = ucitaj_filmove()
    redni_broj = int(input("Unesite redni broj filma za brisanje: ").strip())

    novi_filmovi = [f for f in filmovi if f["redni_broj"] != redni_broj]

    if len(novi_filmovi) == len(filmovi):
        print(f"Film sa rednim brojem {redni_broj} nije pronadjen.")
        return

    sacuvaj_filmove(novi_filmovi)
    print(f"Film sa rednim brojem {redni_broj} je uspesno obrisan.")


# 3. Ispis svih filmova po nazivu i godini
def ispis_po_nazivu_i_godini():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova.")
        return

    sortirani = sorted(filmovi, key=lambda f: (f["naziv"], f["godina"]))
    for film in sortirani:
        print(f"{film['naziv']} ({film['godina']})")


# 4. Pronalazenje filmova u opsegu godina
def filmovi_u_opsegu_godina():
    filmovi = ucitaj_filmove()
    od = int(input("Unesite pocetnu godinu: ").strip())
    do = int(input("Unesite krajnju godinu: ").strip())

    pronadjeni = [f for f in filmovi if od <= f["godina"] <= do]

    if not pronadjeni:
        print(f"Nema filmova u opsegu {od}-{do}.")
        return

    print(f"Filmovi u opsegu {od}-{do}:")
    for film in pronadjeni:
        ispis_filma(film)


# 5. Ispis podataka filma po imenu i godini
def ispis_po_imenu_i_godini():
    filmovi = ucitaj_filmove()
    naziv = input("Unesite naziv filma: ").strip()
    godina = int(input("Unesite godinu: ").strip())

    for film in filmovi:
        if film["naziv"].lower() == naziv.lower() and film["godina"] == godina:
            ispis_filma(film)
            return

    print("Film nije pronadjen.")


# 6. Racunanje proseka trajanja svih filmova
def prosek_trajanja():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova.")
        return

    ukupno_minuta = sum(trajanje_u_minute(f["trajanje"]) for f in filmovi)
    prosek = ukupno_minuta / len(filmovi)
    print(f"Prosecno trajanje svih filmova: {minute_u_trajanje(int(prosek))} ({prosek:.1f} minuta)")


# 7. Racunanje proseka trajanja filmova po zanru
def prosek_trajanja_po_zanru():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova.")
        return

    zanrovi = {}
    for film in filmovi:
        minuti = trajanje_u_minute(film["trajanje"])
        for zanr in film["zanr"]:
            if zanr not in zanrovi:
                zanrovi[zanr] = []
            zanrovi[zanr].append(minuti)

    print("Prosecno trajanje po zanru:")
    for zanr, trajanja in sorted(zanrovi.items()):
        prosek = sum(trajanja) / len(trajanja)
        print(f"  {zanr}: {minute_u_trajanje(int(prosek))} ({prosek:.1f} minuta)")


# 8. Prikaz filmova u opsegu trajanja
def filmovi_u_opsegu_trajanja():
    filmovi = ucitaj_filmove()
    od_str = input("Unesite minimalno trajanje (hh:mm): ").strip()
    do_str = input("Unesite maksimalno trajanje (hh:mm): ").strip()

    od_min = trajanje_u_minute(od_str)
    do_min = trajanje_u_minute(do_str)

    pronadjeni = [f for f in filmovi if od_min <= trajanje_u_minute(f["trajanje"]) <= do_min]

    if not pronadjeni:
        print(f"Nema filmova u opsegu {od_str} - {do_str}.")
        return

    print(f"Filmovi sa trajanjem izmedju {od_str} i {do_str}:")
    for film in pronadjeni:
        ispis_filma(film)


# 9. Ispis filmova u kojima glumi prosledjeni glumac
def filmovi_po_glumcu():
    filmovi = ucitaj_filmove()
    glumac = input("Unesite ime glumca/glumice: ").strip()

    pronadjeni = [f for f in filmovi if any(g.lower() == glumac.lower() for g in f["glavni_glumci"])]

    if not pronadjeni:
        print(f"Nema filmova sa glumcem/glumicom '{glumac}'.")
        return

    print(f"Filmovi u kojima glumi {glumac}:")
    for film in pronadjeni:
        ispis_filma(film)


# 10. Ispis filmova sortiranih po zanru
def filmovi_sortirani_po_zanru():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova.")
        return

    zanr_filmovi = {}
    for film in filmovi:
        for zanr in film["zanr"]:
            if zanr not in zanr_filmovi:
                zanr_filmovi[zanr] = []
            zanr_filmovi[zanr].append(film)

    for zanr in sorted(zanr_filmovi.keys()):
        print(f"--- {zanr} ---")
        for film in zanr_filmovi[zanr]:
            print(f"  {film['naziv']} ({film['godina']})")
        print()


# 11. Promena statusa filma
def promeni_status():
    filmovi = ucitaj_filmove()
    redni_broj = int(input("Unesite redni broj filma: ").strip())

    for film in filmovi:
        if film["redni_broj"] == redni_broj:
            print(f"Trenutni status filma '{film['naziv']}': {film['status']}")
            novi_status = ""
            while novi_status not in ("ODGLEDANO", "PLANIRANO", "ZAPOCETO", "ODUSTAJANJE"):
                novi_status = input("Unesite novi status (ODGLEDANO, PLANIRANO, ZAPOCETO, ODUSTAJANJE): ").strip().upper()
            film["status"] = novi_status

            if novi_status not in ("ODGLEDANO", "ODUSTAJANJE"):
                film["ocena"] = None

            sacuvaj_filmove(filmovi)
            print(f"Status filma '{film['naziv']}' je promenjen na {novi_status}.")
            return

    print(f"Film sa rednim brojem {redni_broj} nije pronadjen.")


# 12. Unos ocene za film
def unesi_ocenu():
    filmovi = ucitaj_filmove()
    redni_broj = int(input("Unesite redni broj filma: ").strip())

    for film in filmovi:
        if film["redni_broj"] == redni_broj:
            if film["status"] not in ("ODGLEDANO", "ODUSTAJANJE"):
                print(f"Film '{film['naziv']}' ima status '{film['status']}' - ocena se moze uneti samo za ODGLEDANO ili ODUSTAJANJE.")
                return

            ocena = int(input("Unesite ocenu (1-10): ").strip())
            if ocena < 1 or ocena > 10:
                print("Ocena mora biti izmedju 1 i 10.")
                return

            film["ocena"] = ocena
            sacuvaj_filmove(filmovi)
            print(f"Ocena filma '{film['naziv']}' je postavljena na {ocena}.")
            return

    print(f"Film sa rednim brojem {redni_broj} nije pronadjen.")


# 13. Ispis filmova sa prosledjenim statusom
def filmovi_po_statusu():
    filmovi = ucitaj_filmove()
    status = input("Unesite status (ODGLEDANO, PLANIRANO, ZAPOCETO, ODUSTAJANJE): ").strip().upper()

    pronadjeni = [f for f in filmovi if f["status"] == status]

    if not pronadjeni:
        print(f"Nema filmova sa statusom '{status}'.")
        return

    print(f"Filmovi sa statusom '{status}':")
    for film in pronadjeni:
        ispis_filma(film)


# 14. Ispis filmova po broju jezika
def filmovi_po_broju_jezika():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova.")
        return

    sortirani = sorted(filmovi, key=lambda f: len(f["jezik"]), reverse=True)
    for film in sortirani:
        print(f"{film['naziv']} - Broj jezika: {len(film['jezik'])} ({', '.join(film['jezik'])})")


# 15. Zapis svih filmova u JSON formatu u .txt fajl
def zapis_u_json():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova za zapis.")
        return

    with open("filmovi_json.txt", "w", encoding="utf-8") as f:
        json.dump(filmovi, f, ensure_ascii=False, indent=4)

    print("Filmovi su uspesno zapisani u 'filmovi_json.txt'.")


# 16. Zapis svih filmova u .csv fajl
def zapis_u_csv():
    filmovi = ucitaj_filmove()
    if not filmovi:
        print("Nema filmova za zapis.")
        return

    with open("filmovi.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Redni broj", "Naziv", "Zanr", "Trajanje", "Glavni glumci", "Godina", "Status", "Ocena", "Jezik"])
        for film in filmovi:
            writer.writerow([
                film["redni_broj"],
                film["naziv"],
                "_".join(film["zanr"]),
                film["trajanje"],
                "_".join(film["glavni_glumci"]),
                film["godina"],
                film["status"],
                film["ocena"] if film["ocena"] is not None else "",
                "_".join(film["jezik"]),
            ])

    print("Filmovi su uspesno zapisani u 'filmovi.csv'.")


def meni():
    while True:
        print("\n========== MENI ==========")
        print("1.  Dodaj novi film")
        print("2.  Obrisi film po rednom broju")
        print("3.  Ispis svih filmova po nazivu i godini")
        print("4.  Pronadji filmove u opsegu godina")
        print("5.  Ispis filma po imenu i godini")
        print("6.  Prosek trajanja svih filmova")
        print("7.  Prosek trajanja po zanru")
        print("8.  Filmovi u opsegu trajanja")
        print("9.  Filmovi po glumcu")
        print("10. Filmovi sortirani po zanru")
        print("11. Promeni status filma")
        print("12. Unesi ocenu za film")
        print("13. Filmovi po statusu")
        print("14. Filmovi po broju jezika")
        print("15. Zapis u JSON (.txt)")
        print("16. Zapis u CSV")
        print("0.  Izlaz")
        print("==========================")

        izbor = input("Izaberite opciju: ").strip()

        if izbor == "1":
            dodaj_film()
        elif izbor == "2":
            obrisi_film()
        elif izbor == "3":
            ispis_po_nazivu_i_godini()
        elif izbor == "4":
            filmovi_u_opsegu_godina()
        elif izbor == "5":
            ispis_po_imenu_i_godini()
        elif izbor == "6":
            prosek_trajanja()
        elif izbor == "7":
            prosek_trajanja_po_zanru()
        elif izbor == "8":
            filmovi_u_opsegu_trajanja()
        elif izbor == "9":
            filmovi_po_glumcu()
        elif izbor == "10":
            filmovi_sortirani_po_zanru()
        elif izbor == "11":
            promeni_status()
        elif izbor == "12":
            unesi_ocenu()
        elif izbor == "13":
            filmovi_po_statusu()
        elif izbor == "14":
            filmovi_po_broju_jezika()
        elif izbor == "15":
            zapis_u_json()
        elif izbor == "16":
            zapis_u_csv()
        elif izbor == "0":
            print("Dovidjenja!")
            break
        else:
            print("Nepoznata opcija, pokusajte ponovo.")


if __name__ == "__main__":
    meni()
