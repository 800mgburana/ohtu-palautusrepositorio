import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

from kps_parempi_tekoaly import KPSParempiTekoaly
from kps_pelaaja_vs_pelaaja import KPSPelaajaVsPelaaja
from kps_tekoaly import KPSTekoaly
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


WEB_DIR = Path(__file__).parent / "web"
PELIT = {}
SIIRROT = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


def uusi_peli(moodi):
    if moodi == "ai":
        peli = KPSTekoaly(Tekoaly())
    elif moodi == "advanced":
        peli = KPSParempiTekoaly(TekoalyParannettu(10))
    elif moodi == "players":
        peli = KPSPelaajaVsPelaaja()
    else:
        raise ValueError("Tuntematon pelimuoto")

    tunniste = str(uuid4())
    PELIT[tunniste] = {"peli": peli, "tuomari": Tuomari(), "moodi": moodi}
    return tunniste


class WebHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        polku = urlparse(self.path).path
        tiedostot = {
            "/": ("index.html", "text/html; charset=utf-8"),
            "/styles.css": ("styles.css", "text/css; charset=utf-8"),
            "/app.js": ("app.js", "text/javascript; charset=utf-8"),
        }

        if polku not in tiedostot:
            self.send_error(404)
            return

        nimi, sisaltotyyppi = tiedostot[polku]
        sisalto = (WEB_DIR / nimi).read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", sisaltotyyppi)
        self.send_header("Content-Length", str(len(sisalto)))
        self.end_headers()
        self.wfile.write(sisalto)

    def do_POST(self):
        polku = urlparse(self.path).path
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            if polku == "/api/game":
                tunniste = uusi_peli(data.get("mode"))
                self._json_vastaus(201, {"id": tunniste, "mode": PELIT[tunniste]["moodi"]})
                return

            osat = polku.strip("/").split("/")
            if len(osat) == 4 and osat[0] == "api" and osat[1] == "game" and osat[3] == "move":
                self._pelaa(osat[2], data)
                return

            self._json_vastaus(404, {"error": "Reittiä ei löydy"})
        except (ValueError, json.JSONDecodeError) as virhe:
            self._json_vastaus(400, {"error": str(virhe)})

    def _pelaa(self, tunniste, data):
        istunto = PELIT.get(tunniste)
        if istunto is None:
            self._json_vastaus(404, {"error": "Peliä ei löydy"})
            return

        pelaajan_siirto = data.get("move")
        toinen_siirto = data.get("secondMove")
        peli = istunto["peli"]
        tuomari = istunto["tuomari"]
        if tuomari.ekan_pisteet >= 5 or tuomari.tokan_pisteet >= 5:
            self._json_vastaus(400, {"error": "Peli on jo päättynyt"})
            return

        if not peli._onko_ok_siirto(pelaajan_siirto):
            self._json_vastaus(400, {"error": "Valitse kivi, paperi tai sakset"})
            return

        if istunto["moodi"] == "players":
            if not peli._onko_ok_siirto(toinen_siirto):
                self._json_vastaus(400, {"error": "Toisen pelaajan siirto puuttuu"})
                return
            vastustajan_siirto = toinen_siirto
        else:
            tekoaly = peli.tekoaly
            vastustajan_siirto = tekoaly.anna_siirto()
            tekoaly.aseta_siirto(pelaajan_siirto)

        vanhat_pisteet = (tuomari.ekan_pisteet, tuomari.tokan_pisteet, tuomari.tasapelit)
        tuomari.kirjaa_siirto(pelaajan_siirto, vastustajan_siirto)
        uudet_pisteet = (tuomari.ekan_pisteet, tuomari.tokan_pisteet, tuomari.tasapelit)
        if uudet_pisteet[0] > vanhat_pisteet[0]:
            tulos = "win"
        elif uudet_pisteet[1] > vanhat_pisteet[1]:
            tulos = "loss"
        else:
            tulos = "tie"

        peli_paattyi = tuomari.ekan_pisteet == 5 or tuomari.tokan_pisteet == 5

        self._json_vastaus(200, {
            "playerMove": pelaajan_siirto,
            "opponentMove": vastustajan_siirto,
            "result": tulos,
            "score": {
                "player": tuomari.ekan_pisteet,
                "opponent": tuomari.tokan_pisteet,
                "ties": tuomari.tasapelit,
            },
            "gameOver": peli_paattyi,
        })

    def _json_vastaus(self, tila, data):
        sisalto = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(tila)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(sisalto)))
        self.end_headers()
        self.wfile.write(sisalto)


if __name__ == "__main__":
    osoite = ("127.0.0.1", 8000)
    print(f"Peli käynnissä osoitteessa http://{osoite[0]}:{osoite[1]}")
    ThreadingHTTPServer(osoite, WebHandler).serve_forever()
