from src.search_result import SearchResult, ResultInWord

from src import config


class SearchResultDisplayer:
    def __init__(self, search_result: SearchResult):
        self.result = search_result

    @staticmethod
    def _output_results_in_word(item: ResultInWord):
        print(config.COLOR_GREEN + item.word_name + config.COLOR_RESET + ":")

        for definition in item.matching_defs:
            print(definition)

    def __call__(self):
        for item in self.result.get_items():
            self._output_results_in_word(item)

        print("")
