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
[https://amazon.com.br/dp/ABC123](https://amazon.com.br/dp/ABC123)
"""

    assert (
        parser.extract_name(text, KEYWORDS)
        == "amd ryzen 5 5500"
    )


def test_extract_price():
    assert parser.extract_price("r$468,90") == "468,90"
    assert parser.extract_price("r$ 468") == "468"
    assert parser.extract_price("rs100") == "100"
    assert parser.extract_price("sem preço") is None
    assert parser.extract_price("r$ 1000") == "1000"
    assert parser.extract_price("r$ 1000,10") == "1000,10"
    assert parser.extract_price("r$ 1.000") == "1000"
    assert parser.extract_price("r$ 1.000,10") == "1000,10"


def test_extract_link():
    assert (
        parser.extract_link(
            "[https://amazon.com.br/dp/ABC123]"
            "(https://amazon.com.br/dp/ABC123)"
        )
        == "https://amazon.com.br/dp/ABC123"
    )

    assert (
        parser.extract_link(
            "https://amazon.com.br/dp/ABC123(Anuncio)"
        )
        == "https://amazon.com.br/dp/ABC123"
    )

    assert (
        parser.extract_link(
            "https://amazon.com.br/dp/ABC123"
        )
        == "https://amazon.com.br/dp/ABC123"
    )

    assert parser.extract_link("sem link") is None


def test_build_deal_without_coupon():
    message = """
🔥 AMD Ryzen 5 5500

💵 R$ 468,90

[https://amazon.com.br/dp/ABC123](https://amazon.com.br/dp/ABC123)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.nome == "amd ryzen 5 5500"
    assert deal.preco == "468,90"
    assert deal.cupom is None
    assert deal.link_item == "https://amazon.com.br/dp/ABC123"
    assert deal.link_cupom is None
    assert deal.origem == "telegram"
    assert deal.descricao == message


def test_build_deal_with_coupon():
    message = """
🚨 Monitor Gamer AOC AGON CS2 25" 310Hz 0.3ms HDR400 IPS

💰 R$ 1.277 em até 12x

🪙 Cupom: **`SOAMAZON`**

🔗 Link do produto:
****[https://www.amazon.com.br/dp/B0FJNTHL39/?tag=placadevideobrasil-20](https://www.amazon.com.br/dp/B0FJNTHL39/?tag=placadevideobrasil-20)****

(Anúncio)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.nome == (
        'monitor gamer aoc agon cs2 25" 310hz 0.3ms hdr400 ips'
    )
    assert deal.preco == "1277"
    assert deal.cupom == "SOAMAZON"
    assert (
        deal.link_item
        == "https://www.amazon.com.br/dp/"
        "B0FJNTHL39/?tag=placadevideobrasil-20"
    )
    assert deal.link_cupom is None
    assert deal.origem == "telegram"
    assert deal.descricao == message


def test_build_deal_with_coupon_in_middle_of_sentence():
    message = """
🚨 AMD Ryzen 5 5500 100100000457BOX

💰🔥 Valor: R$ 509,00 10x sem juros

**Cupom:** `SOAMAZON`

Frete Varia por Estado

✅ Link:
****[https://www.amazon.com.br/dp/B09VCJ171S/?tag=placadevideobrasil-20](https://www.amazon.com.br/dp/B09VCJ171S/?tag=placadevideobrasil-20)****

(Anúncio)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.cupom == "SOAMAZON"
    assert (
        deal.link_item
        == "https://www.amazon.com.br/dp/"
        "B09VCJ171S/?tag=placadevideobrasil-20"
    )


def test_build_deal_with_multiple_coupons():
    message = """
🚨 Daily T-shirt Insider - 96% Viscose e 4% Elastano

🔥 Fem: R$ 45 no PIX
🔥 Masc: R$ 62 no PIX

🏷 Cupom: **`OFICIALMODA`** ou **`ACHADINHO`**

****[https://meli.la/1xFrtjJ](https://meli.la/1xFrtjJ)****

(Anúncio)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=["t-shirt"],
    )

    assert deal is not None
    assert deal.cupom == "OFICIALMODA, ACHADINHO"
    assert deal.link_item == "https://meli.la/1xFrtjJ"


def test_build_deal_with_uppercase_coupon_keyword():
    message = """
🚨 Monitor Gamer AOC

POR: R$ 15,20 REAIS E FRETE GRÁTIS PRIME

CUPOM: **`LIMPA20`**

LINK: ****[https://www.amazon.com.br/dp/B0DNY6BZDR](https://www.amazon.com.br/dp/B0DNY6BZDR)****

(Anúncio)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.preco == "15,20"
    assert deal.cupom == "LIMPA20"


def test_build_deal_without_coupon_line():
    message = """
🚨 Monitor AOC

💵 R$ 981

Loja Oficial

****[https://www.amazon.com.br/dp/B0DKG7FQGL](https://www.amazon.com.br/dp/B0DKG7FQGL)****

(Anúncio)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.cupom is None
    assert (
        deal.link_item
        == "https://www.amazon.com.br/dp/B0DKG7FQGL"
    )


def test_build_deal_with_empty_coupon_line():
    message = """
🚨 AMD Ryzen 5 5500

💰 R$ 509,00

**🏷 Cupom:**

🚗 Frete Varia por Estado

****[https://www.amazon.com.br/dp/B09VCJ171S](https://www.amazon.com.br/dp/B09VCJ171S)****

(Anúncio)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is not None
    assert deal.cupom is None
    assert (
        deal.link_item
        == "https://www.amazon.com.br/dp/B09VCJ171S"
    )


def test_build_deal_returns_none_without_required_data():
    message = """
Bom dia pessoal!

Nos sigam no Instagram:
[https://instagram.com/dealflow](https://instagram.com/dealflow)
"""

    deal = parser.build_deal(
        message=message,
        origem="telegram",
        keywords=KEYWORDS,
    )

    assert deal is None