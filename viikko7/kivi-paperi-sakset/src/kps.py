from tuomari import Tuomari

class KPS:
    def __init__(self, tekoaly=None):
        self.tekoaly = None
        if tekoaly: self.tekoaly = tekoaly 

    def pelaa(self):
        tuomari = Tuomari()

        ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
        tokan_siirto = self._toinen_siirto()

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if tuomari.ekan_pisteet == 5 or tuomari.tokan_pisteet == 5:
                break

            ekan_siirto = input("Ensimmäisen pelaajan siirto: ")
            tokan_siirto = self._toinen_siirto()
            if self.tekoaly: self.tekoaly.aseta_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _toinen_siirto(self):
        if self.tekoaly: 
            tokan_siirto = self.tekoaly.anna_siirto()
            print(f"Tietokone valitsi: {tokan_siirto}")
        else:
            tokan_siirto = input("Toisen pelaajan siirto: ")
        return tokan_siirto

    def _onko_ok_siirto(self, siirto):
        return siirto in ["k", "p", "s"]
