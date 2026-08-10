import json
from datetime import datetime
from pathlib import Path

from dealflow.annotation import Deal


FIXTURE_PATH = Path(__file__).parent.parent / "fixtures" / "deals.json"


def load_fixture():
    with FIXTURE_PATH.open(encoding="utf-8") as file:
        return json.load(file)


def deal_exists(deal: Deal, deals: list[dict]) -> bool:
    links = [item["link_item"] for item in deals]

    return deal.link_item in links


def test_deal_exists_by_link():
    deals = load_fixture()

    deal = Deal(
        nome=deals[0]["nome"],
        preco=deals[0]["preco"],
        cupom=deals[0]["cupom"],
        data=datetime.fromisoformat(deals[0]["data"]),
        link_item=deals[0]["link_item"],
        link_cupom=deals[0]["link_cupom"],
        descricao=deals[0]["descricao"],
        origem=deals[0]["origem"],
    )

    assert deal_exists(deal, deals) is True


def test_deal_does_not_exist_by_link():
    deals = load_fixture()

    deal = Deal(
        nome="Produto inexistente",
        preco="R$ 100",
        cupom=None,
        data=datetime.fromisoformat("2026-08-07T14:17:57+00:00"),
        link_item="https://www.amazon.com.br/dp/NAOEXISTE123",
        link_cupom=None,
        descricao="Produto para teste de duplicidade",
        origem="telegram",
    )

    assert deal_exists(deal, deals) is False