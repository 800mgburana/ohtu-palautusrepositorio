import re

from query import QueryBuilder


_TOKEN = re.compile(r"\s*(>=|[=<()]|\d+|[A-Za-z_][A-Za-z0-9_]*)")


class _Parser:
    """Parse expressions using the precedence: not, and, then or."""

    def __init__(self, query):
        query = query.strip()
        self._tokens = []
        position = 0

        while position < len(query):
            match = _TOKEN.match(query, position)
            if match is None:
                raise ValueError(f"Invalid query syntax at position {position}")
            self._tokens.append(match.group(1))
            position = match.end()

        self._position = 0

    def parse(self):
        result = self._parse_or()
        if self._position != len(self._tokens):
            raise ValueError(f"Unexpected token: {self._peek()}")
        return result.build()

    def _parse_or(self):
        result = self._parse_and()
        while self._accept("or"):
            result = QueryBuilder().one_of(result, self._parse_and())
        return result

    def _parse_and(self):
        result = self._parse_not()
        while self._accept("and"):
            result = result.and_query(self._parse_not())
        return result

    def _parse_not(self):
        if self._accept("not"):
            return self._parse_not().negate()
        return self._parse_primary()

    def _parse_primary(self):
        if self._accept("("):
            result = self._parse_or()
            self._expect(")")
            return result

        attribute = self._take()
        operator = self._take()

        if attribute == "team" and operator == "=":
            return QueryBuilder().plays_in(self._take())

        if attribute != "team" and operator in (">=", "<"):
            value = self._take()
            if not value.isdigit():
                raise ValueError(f"Expected a number, got: {value}")
            builder = QueryBuilder()
            if operator == ">=":
                return builder.has_at_least(int(value), attribute)
            return builder.has_fewer_than(int(value), attribute)

        raise ValueError(f"Invalid condition: {attribute} {operator}")

    def _peek(self):
        if self._position >= len(self._tokens):
            return "end of query"
        return self._tokens[self._position]

    def _take(self):
        token = self._peek()
        if token == "end of query":
            raise ValueError("Unexpected end of query")
        self._position += 1
        return token

    def _accept(self, token):
        if self._peek() == token:
            self._position += 1
            return True
        return False

    def _expect(self, token):
        if not self._accept(token):
            raise ValueError(f"Expected '{token}', got: {self._peek()}")


def parse(query):
    """Parse a query-language string and return its matcher."""
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    return _Parser(query).parse()
