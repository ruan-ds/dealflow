from dealflow.annotation.models import Deal
from dealflow.scraper import Parser
from dealflow.config import KEYWORDS


class Rules:
    def __init__(self):
        self.keywords = KEYWORDS
        self.parser = Parser()

    def match_keyword(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)

        return self.parser.extract_name(
            normalized,
            self.keywords,
        )

    def match_price(self, message: str) -> float | None:
        normalized = self.parser.normalize(message)

        return self.parser.extract_price(normalized)

    def match_link(self, message: str) -> str | None:
        normalized = self.parser.normalize(message)

        return self.parser.extract_link(normalized)

    def is_candidate(
        self,
        *,
        message: str,
        data,
        origem: str,
    ) -> Deal | None:
        name = self.match_keyword(message)
        price = self.match_price(message)
        link = self.match_link(message)

        if name is None or price is None or link is None:
            return None

        return Deal(
            nome=name,
            preco=price,
            cupom=None,
            data=data,
            link_item=link,
            link_cupom=None,
            descricao=message,
            origem=origem,
        )