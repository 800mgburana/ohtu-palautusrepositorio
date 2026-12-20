class Sovelluslogiikka:
    def __init__(self, arvo=0):
        self._arvo = arvo
        self._edellinen_arvo = [None]

    def miinus(self, operandi):
        self.aseta_edellinen_arvo()
        self._arvo = self._arvo - operandi

    def plus(self, operandi):
        self.aseta_edellinen_arvo()
        self._arvo = self._arvo + operandi

    def nollaa(self):
        self.aseta_edellinen_arvo()
        self._arvo = 0

    def aseta_arvo(self, arvo):
        self._arvo = arvo

    def aseta_edellinen_arvo(self):
        self._edellinen_arvo.append(self._arvo)

    def arvo(self):
        return self._arvo

    def kumoa(self):
        if self._edellinen_arvo != None: 
            self._arvo = self._edellinen_arvo[-1]
            self._edellinen_arvo.pop()