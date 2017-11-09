

class SearchIn:
    def search(self, match_func, entries) -> list:
        raise NotImplementedError()

    @staticmethod
    def search_in_idiom_expression(match_func, idioms):
        matches = [match_func(idiom.expression) for idiom in idioms]
        matches = [x for x in matches if x is not None]

        return matches


class SearchNowhere(SearchIn):
    def search(self, match_func, entries) -> list:
        pass


class SearchInSense(SearchIn):
    def search(self, match_func, entries) -> list:
        # TODO: how do you test this method?
        matches = [match_func(entry.sense) for entry in entries]
        matches = [x for x in matches if x is not None]

        return matches


class SearchInExamples(SearchIn):
    def search(self, match_func, entries) -> list:
        matches = []

        for entry in entries:
            new_matches = [match_func(example) for example in entry.examples]
            new_matches = [x for x in new_matches if x is not None]
            matches += new_matches

        return matches
