from dealflow.annotation import Deal

from .sheets import get_sheet


class DealRepository:
    def exists(self, deal: Deal) -> bool:
        sheet = get_sheet()

        link_column = sheet.find("link_item").col
        links = sheet.col_values(link_column)

        return deal.link_item in links

    def save(self, deal: Deal) -> None:
        sheet = get_sheet()

        sheet.append_row([
            deal.nome,
            float(deal.preco.replace(",", ".")),
            deal.cupom,
            deal.data.strftime("%d/%m/%Y %H:%M"),
            deal.link_item,
            deal.link_cupom,
            deal.descricao,
            deal.origem,
        ])