from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from kps_parempi_tekoaly import KPSParempiTekoaly


def main():
    pelin_lopputeksti = (
        "Peli loppuu, kun pelaaja saa vähintään kolme voittoa ja johtaa kahdella "
        "tai antaa virheellisen siirron"
    )

    while True:
        print("Valitse pelataanko"
              "\n (a) Ihmistä vastaan"
              "\n (b) Tekoälyä vastaan"
              "\n (c) Parannettua tekoälyä vastaan"
              "\nMuilla valinnoilla lopetetaan"
              )

        vastaus = input()

        if vastaus.endswith("a"):
            print(pelin_lopputeksti)
            kaksinpeli = KPSPelaajaVsPelaaja()
            kaksinpeli.pelaa()

        elif vastaus.endswith("b"):
            print(pelin_lopputeksti)
            yksinpeli = KPSTekoaly()
            yksinpeli.pelaa()

        elif vastaus.endswith("c"):
            print(pelin_lopputeksti)
            haastava_yksinpeli = KPSParempiTekoaly()
            haastava_yksinpeli.pelaa()
            
        else:
            break


if __name__ == "__main__":
    main()
