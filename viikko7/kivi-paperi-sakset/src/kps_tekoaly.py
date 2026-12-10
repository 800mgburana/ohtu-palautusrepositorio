from kps import KPS
from tekoaly import Tekoaly


class KPSTekoaly(KPS):
    def __init__(self, tekoaly=Tekoaly()):
        super().__init__(tekoaly)
