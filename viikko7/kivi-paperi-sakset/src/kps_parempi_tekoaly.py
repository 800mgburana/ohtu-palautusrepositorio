from kps import KPS
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPS):
    def __init__(self, tekoaly=None):
        super().__init__(tekoaly if tekoaly is not None else TekoalyParannettu(10))
