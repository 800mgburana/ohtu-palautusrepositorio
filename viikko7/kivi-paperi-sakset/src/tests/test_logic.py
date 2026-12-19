import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_tekoaly import KPSTekoaly
from tekoaly_parannettu import TekoalyParannettu


class TekoalyParannettuTest(unittest.TestCase):
    def test_muistin_koko_on_positiivinen_kokonaisluku(self):
        for koko in (0, -1, 1.5, True):
            with self.subTest(koko=koko), self.assertRaises(ValueError):
                TekoalyParannettu(koko)

    def test_tasatilanteessa_valitaan_ensimmainen_yleisin_siirto(self):
        tekoaly = TekoalyParannettu(5)
        for siirto in ("k", "p", "k", "s", "k"):
            tekoaly.aseta_siirto(siirto)

        # Kiven jälkeen esiintyneet paperi ja sakset ovat tasoissa,
        # joten laskentajärjestyksessä ensin oleva paperi valitaan.
        self.assertEqual(tekoaly.anna_siirto(), "s")

    def test_muisti_korvaa_vanhimman_siirron_tayttyessaan(self):
        tekoaly = TekoalyParannettu(2)
        tekoaly.aseta_siirto("k")
        tekoaly.aseta_siirto("p")
        tekoaly.aseta_siirto("s")

        self.assertEqual(tekoaly._muisti, ["p", "s"])

    def test_ennustaa_toistuvan_siirron_jatkon(self):
        tekoaly = TekoalyParannettu(5)
        for siirto in ("k", "p", "k", "p", "k"):
            tekoaly.aseta_siirto(siirto)

        self.assertEqual(tekoaly.anna_siirto(), "s")


class PeliTekoalyTest(unittest.TestCase):
    def test_oletus_tekoalyoliot_eivat_jakudu_pelien_valilla(self):
        self.assertIsNot(KPSTekoaly().tekoaly, KPSTekoaly().tekoaly)
        self.assertIsNot(KPSParempiTekoaly().tekoaly, KPSParempiTekoaly().tekoaly)

    def test_invalid_move_is_not_added_to_ai_memory(self):
        class TallentavaTekoaly:
            def __init__(self):
                self.tallennetut_siirrot = []

            def aseta_siirto(self, siirto):
                self.tallennetut_siirrot.append(siirto)

            def anna_siirto(self):
                return "p"

        tekoaly = TallentavaTekoaly()
        peli = KPSTekoaly(tekoaly)
        with patch("builtins.input", side_effect=["k", "virheellinen"]), redirect_stdout(StringIO()):
            peli.pelaa()

        self.assertEqual(tekoaly.tallennetut_siirrot, ["k"])


if __name__ == "__main__":
    unittest.main()
