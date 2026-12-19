from kps import KPS
from tekoaly import Tekoaly


class KPSTekoaly(KPS):
    def __init__(self, tekoaly=None):
        super().__init__(tekoaly if tekoaly is not None else Tekoaly())
