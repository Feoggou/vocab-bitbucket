

class SearchIn:
    def search(self, match_func, groups) -> list:
        raise NotImplementedError()

    @staticmethod
    def search_in_idiom_expression(match_func, groups):
        matches = [match_func(group.expression) for group in groups]
        matches = [x for x in matches if x is not None]

        return matches


class SearchNowhere(SearchIn):
    def search(self, match_func, groups) -> list:
        pass


class SearchInSense(SearchIn):
    def search(self, match_func, groups) -> list:
        # TODO: how do you test this method?
        matches = [match_func(group.sense) for group in groups]
        matches = [x for x in matches if x is not None]

        return matches


class SearchInExamples(SearchIn):
    def search(self, match_func, groups) -> list:
        matches = []

        for group in groups:
            new_matches = [match_func(example) for example in group.examples]
            new_matches = [x for x in new_matches if x is not None]
            matches += new_matches

        return matches
