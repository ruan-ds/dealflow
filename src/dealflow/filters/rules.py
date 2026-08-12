from dealflow.scraper import Parser
from dealflow.config import KEYWORDS


class Rules:
    def __init__(self):
        self.keywords = KEYWORDS
        self.parser = Parser()

    def match_keyword(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)
        return self.parser.extract_name(normalized, self.keywords)

    def match_price(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)
        return self.parser.extract_price(normalized)

    def match_link(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)
        return self.parser.extract_link(normalized)

    def is_candidate(self, message: str) -> bool:
        return (
            self.match_keyword(message) is not None
            and self.match_price(message) is not None
            and self.match_link(message) is not None
        )