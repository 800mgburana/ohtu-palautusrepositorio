import http.client
import json
import sys
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.error import HTTPError
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import web


class WebApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), web.WebHandler)
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def setUp(self):
        with web.PELIT_LUKKO:
            web.PELIT.clear()

    def post(self, path, payload):
        request = Request(
            self.base_url + path,
            data=payload if isinstance(payload, bytes) else json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            response = urlopen(request)
        except HTTPError as error:
            response = error
        return response.code, json.loads(response.read())

    def new_game(self, mode="players"):
        status, response = self.post("/api/game", {"mode": mode})
        self.assertEqual(status, 201)
        return response["id"]

    def test_rejects_invalid_json_payload_shapes_and_game_modes(self):
        self.assertEqual(self.post("/api/game", b"{")[0], 400)
        self.assertEqual(self.post("/api/game", ["players"])[0], 400)
        self.assertEqual(self.post("/api/game", {"mode": "unknown"})[0], 400)

    def test_rejects_oversized_body(self):
        payload = b" " * (web.PYYNNON_ENIMMAISKOKO + 1)
        status, _ = self.post("/api/game", payload)
        self.assertEqual(status, 413)

    def test_rejects_missing_or_invalid_moves_and_unknown_games(self):
        game_id = self.new_game()
        self.assertEqual(self.post(f"/api/game/{game_id}/move", {})[0], 400)
        self.assertEqual(self.post(f"/api/game/{game_id}/move", {"move": "invalid"})[0], 400)
        self.assertEqual(self.post(f"/api/game/missing/move", {"move": "k"})[0], 404)

    def test_rejects_moves_after_game_has_ended(self):
        game_id = self.new_game()
        for _ in range(3):
            status, _ = self.post(
                f"/api/game/{game_id}/move",
                {"move": "k", "secondMove": "s"},
            )
            self.assertEqual(status, 200)

        self.assertEqual(
            self.post(f"/api/game/{game_id}/move", {"move": "k", "secondMove": "s"})[0],
            400,
        )

    def test_limits_number_of_stored_games(self):
        old_limit = web.PELIT_ENIMMAISMAARA
        try:
            web.PELIT_ENIMMAISMAARA = 2
            first = self.new_game()
            self.new_game()
            self.new_game()
            self.assertNotIn(first, web.PELIT)
            self.assertEqual(len(web.PELIT), 2)
        finally:
            web.PELIT_ENIMMAISMAARA = old_limit

    def test_rejects_missing_content_length(self):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port)
        connection.putrequest("POST", "/api/game")
        connection.putheader("Connection", "close")
        connection.endheaders()
        response = connection.getresponse()
        self.assertEqual(response.status, 400)
        response.read()
        connection.close()

    def test_rejects_non_numeric_content_length(self):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port)
        connection.putrequest("POST", "/api/game")
        connection.putheader("Content-Length", "invalid")
        connection.putheader("Connection", "close")
        connection.endheaders()
        response = connection.getresponse()
        self.assertEqual(response.status, 400)
        response.read()
        connection.close()


if __name__ == "__main__":
    unittest.main()
