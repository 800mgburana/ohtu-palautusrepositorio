from kps import KPS
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KPS):
    def __init__(self, tekoaly=TekoalyParannettu(10)):
        super().__init__(tekoaly)