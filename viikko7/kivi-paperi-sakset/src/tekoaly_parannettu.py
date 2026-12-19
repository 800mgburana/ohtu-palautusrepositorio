# "Muistava tekoäly"
class TekoalyParannettu:
    def __init__(self, muistin_koko):
        if type(muistin_koko) is not int or muistin_koko <= 0:
            raise ValueError("Muistin koon täytyy olla positiivinen kokonaisluku")

        self._muisti = [None] * muistin_koko
        self._vapaa_muisti_indeksi = 0

    def aseta_siirto(self, siirto):
        # jos muisti täyttyy, unohdetaan viimeinen alkio
        if self._vapaa_muisti_indeksi == len(self._muisti):
            for i in range(1, len(self._muisti)):
                self._muisti[i - 1] = self._muisti[i]
            self._vapaa_muisti_indeksi = self._vapaa_muisti_indeksi - 1

        self._muisti[self._vapaa_muisti_indeksi] = siirto
        self._vapaa_muisti_indeksi = self._vapaa_muisti_indeksi + 1

    def anna_siirto(self):
        if self._vapaa_muisti_indeksi == 0 or self._vapaa_muisti_indeksi == 1: return "k"
        viimeisin_siirto = self._muisti[self._vapaa_muisti_indeksi - 1]
        k = p = s = 0

        for i in range(0, self._vapaa_muisti_indeksi - 1):
            if viimeisin_siirto == self._muisti[i]:
                seuraava = self._muisti[i + 1]

                if seuraava == "k":
                    k = k + 1
                elif seuraava == "p":
                    p = p + 1
                else:
                    s = s + 1

        # Tasatilanteessa valitaan ensimmäinen suurimman määrän siirtoista.
        yleisin_siirto = max(("k", "p", "s"), key={"k": k, "p": p, "s": s}.get)
        return {"k": "p", "p": "s", "s": "k"}[yleisin_siirto]

        # Tehokkaampiakin tapoja löytyy, mutta niistä lisää
        # Johdatus Tekoälyyn kurssilla!
