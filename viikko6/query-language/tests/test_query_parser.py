import unittest

from player import Player
from query_parser import parse


class QueryParserTest(unittest.TestCase):
    def setUp(self):
        self.players = [
            Player("NYR scorer", "NYR", 12, 8),
            Player("NYR low scorer", "NYR", 5, 3),
            Player("PHI scorer", "PHI", 8, 12),
            Player("EDM star", "EDM", 20, 35),
        ]

    def matching_names(self, query):
        matcher = parse(query)
        return [player.name for player in self.players if matcher.test(player)]

    def test_not_negates_a_condition(self):
        self.assertEqual(
            self.matching_names("not team = NYR"),
            ["PHI scorer", "EDM star"],
        )

    def test_simple_query_combines_conditions(self):
        self.assertEqual(
            self.matching_names("team = NYR and goals >= 10 and goals < 20"),
            ["NYR scorer"],
        )

    def test_not_negates_a_parenthesized_query(self):
        self.assertEqual(
            self.matching_names("not (team = NYR or goals < 10)"),
            ["EDM star"],
        )

    def test_not_has_higher_precedence_than_and(self):
        self.assertEqual(
            self.matching_names("not team = NYR and assists >= 10"),
            ["PHI scorer", "EDM star"],
        )

    def test_and_has_higher_precedence_than_or(self):
        self.assertEqual(
            self.matching_names(
                "team = PHI and assists >= 10 and goals < 10 or "
                "team = EDM and points >= 50"
            ),
            ["PHI scorer", "EDM star"],
        )

    def test_parentheses_override_precedence(self):
        self.assertEqual(
            self.matching_names("not (team = NYR and goals >= 10)"),
            ["NYR low scorer", "PHI scorer", "EDM star"],
        )


if __name__ == "__main__":
    unittest.main()
