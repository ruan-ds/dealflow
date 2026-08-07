from dealflow.config import now_sp
from dealflow.scraper import Parser


KEYWORDS = [
    "ryzen",
    "ssd",
    "monitor",
    "placa",
]

parser = Parser()


def test_normalize():
    text = "**🔥 Ryzen 5 5500**"

    assert parser.normalize(text) == "ryzen 5 5500"


def test_extract_name():
    text = """
amd ryzen 5 5500

r$ 468,90
https://amazon.com.br/dp/ABC123
"""

    assert (
        parser.extract_name(text, KEYWORDS)
        == "amd ryzen 5 5500"
    )


def test_extract_price():
    assert parser.extract_price("r$468,90") == 468.90
    assert parser.extract_price("r$ 468") == 468.0
    assert parser.extract_price("rs100") == 100.0
    assert parser.extract_price("sem preço") is None


def test_extract_link():
    assert (
        parser.extract_link(
            "https://amazon.com.br/dp/ABC123"
        )
        == "https://amazon.com.br/dp/ABC123"
    )

    assert (
        parser.extract_link(
            "https://amazon.com.br/dp/ABC123(Anuncio)"
        )
        == "https://amazon.com.br/dp/ABC123"
    )

    assert parser.extract_link("sem link") is None


def test_build_deal():
    message = """
🔥 AMD Ryzen 5 5500

💵 R$ 468,90

https://amazon.com.br/dp/ABC123
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.nome == "amd ryzen 5 5500"
    assert deal.preco == 468.90
    assert (
        deal.link_item
        == "https://amazon.com.br/dp/ABC123"
    )
    assert deal.cupom is None
    assert deal.link_cupom is None
    assert deal.origem == "telegram"
    assert deal.descricao == message


def test_build_deal_returns_none():
    message = """
Bom dia pessoal!

Nos sigam no Instagram:
https://instagram.com/dealflow
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is None