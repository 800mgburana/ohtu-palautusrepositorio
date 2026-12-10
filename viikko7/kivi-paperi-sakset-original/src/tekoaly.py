class Tekoaly:
    def __init__(self):
        self._siirto = 0

    def anna_siirto(self):
        self._siirto = (self._siirto + 1)%3

        vastaukset = {0: "k", 1: "p"}
        if self._siirto in vastaukset: return vastaukset[self._siirto] 
        return "s"

    def aseta_siirto(self, siirto):
        # ei tehdä mitään
        pass
