from tuomari import Tuomari

class KPS:
    def __init__(self, tekoaly=None):
        self.tekoaly = None
        if tekoaly is not None:
            self.tekoaly = tekoaly

    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")

        while self.onko_ok_siirto(ekan_siirto):
            if self.tekoaly is not None:
                self.tekoaly.aseta_siirto(ekan_siirto)
            tokan_siirto = self._toinen_siirto()
            if not self.onko_ok_siirto(tokan_siirto):
                break

            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if self.peli_paattynyt(tuomari):
                break

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")

        print("Kiitos!")
        print(tuomari)

    def _toinen_siirto(self):
        if self.tekoaly is not None:
            tokan_siirto = self.tekoaly.anna_siirto()
            print(f"Tietokone valitsi: {tokan_siirto}")
        else:
            tokan_siirto = input("Toisen pelaajan siirto: ")
        return tokan_siirto

    def _onko_ok_siirto(self, siirto):
        return self.onko_ok_siirto(siirto)

    def onko_ok_siirto(self, siirto):
        return siirto in ["k", "p", "s"]

    def _win_conditions(self, tuomari):
        return self.peli_paattynyt(tuomari)

    def peli_paattynyt(self, tuomari):
        return (
            tuomari.ekan_pisteet >= 3
            and tuomari.ekan_pisteet - tuomari.tokan_pisteet >= 2
        ) or (
            tuomari.tokan_pisteet >= 3
            and tuomari.tokan_pisteet - tuomari.ekan_pisteet >= 2
        )
