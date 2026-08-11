import pytest

from dealflow.annotation import Deal
from dealflow.config import now_sp
from dealflow.storage import DealRepository, get_sheet


def test_google_sheet_append():
    sheet = get_sheet()

    sheet.append_row([
        "Teste DealFlow",
        "100",
    ])


def test_repository_save():
    repository = DealRepository()

    deal = Deal(
        nome="Teste DealFlow",
        preco="100",
        cupom=None,
        data=now_sp(),
        link_item="https://example.com/teste",
        link_cupom=None,
        descricao="Teste de persistência",
        origem="teste",
    )

    repository.save(deal)


@pytest.mark.parametrize(
    "deal",
    [
        Deal(
            nome="Teste DealFlow 1",
            preco="100",
            cupom=None,
            data=now_sp(),
            link_item="https://example.com/teste-1",
            link_cupom=None,
            descricao="Teste de persistência 1",
            origem="teste",
        ),
        Deal(
            nome="Teste DealFlow 2",
            preco="200",
            cupom="TESTE10",
            data=now_sp(),
            link_item="https://example.com/teste-2",
            link_cupom="https://example.com/cupom-2",
            descricao="Teste de persistência 2",
            origem="teste",
        ),
        Deal(
            nome="Teste DealFlow 3",
            preco="300",
            cupom="TESTE20",
            data=now_sp(),
            link_item="https://example.com/teste-3",
            link_cupom="https://example.com/cupom-3",
            descricao="Teste de persistência 3",
            origem="teste",
        ),
    ],
)
def test_repository_save_multiple_deals(deal):
    repository = DealRepository()

    repository.save(deal)