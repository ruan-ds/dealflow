from datetime import datetime

from dealflow.annotation import Deal
from dealflow.storage import DealRepository


def test_deal_exists_by_link():
    deal = Deal(
        nome='Monitor Gamer AOC AGON CS2 25" 310Hz',
        preco="R$ 1.277",
        cupom="SOAMAZON",
        data=datetime.fromisoformat("2026-08-07T14:17:57+00:00"),
        link_item=(
            "https://www.amazon.com.br/dp/"
            "B0FJNTHL39/?tag=placadevideobrasil-20"
        ),
        link_cupom=None,
        descricao='Monitor Gamer AOC AGON CS2 25" 310Hz 0.3ms HDR400 IPS',
        origem="telegram",
    )

    repository = DealRepository()

    assert repository.exists(deal) is True


def test_deal_does_not_exist_by_link():
    deal = Deal(
        nome="Produto inexistente",
        preco="R$ 100",
        cupom=None,
        data=datetime.fromisoformat("2026-08-10T00:00:00+00:00"),
        link_item="https://www.amazon.com.br/dp/NAOEXISTE123",
        link_cupom=None,
        descricao="Produto criado apenas para testar inexistência",
        origem="telegram",
    )

    repository = DealRepository()

    assert repository.exists(deal) is False