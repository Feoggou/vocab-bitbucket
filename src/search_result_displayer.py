from src.search_result import SearchResult


class SearchResultDisplayer:
    def __init__(self, search_result: SearchResult):
        self.result = search_result

    def __call__(self):
        for item in self.result.get_items():
            print(item)
