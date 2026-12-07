from matchers import All, And, HasAtLeast, HasFewerThan, Not, PlaysIn, Or


class QueryBuilder:
    def __init__(self, matcher=None):
        self._matcher = matcher if matcher is not None else All()

    def _with_matcher(self, matcher):
        return QueryBuilder(And(self._matcher, matcher))

    def and_query(self, query):
        matcher = query._matcher if isinstance(query, QueryBuilder) else query
        return self._with_matcher(matcher)

    def negate(self):
        return QueryBuilder(Not(self._matcher))

    def plays_in(self, team):
        return self._with_matcher(PlaysIn(team))

    def has_at_least(self, value, attribute):
        return self._with_matcher(HasAtLeast(value, attribute))

    def has_fewer_than(self, value, attribute):
        return self._with_matcher(HasFewerThan(value, attribute))

    def build(self):
        return self._matcher

    def one_of(self, *queries):
        matchers = [
            query._matcher if isinstance(query, QueryBuilder) else query
            for query in queries
        ]
        return self._with_matcher(Or(*matchers))
