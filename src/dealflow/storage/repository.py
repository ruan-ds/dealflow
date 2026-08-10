from dealflow.annotation import Deal

from .sheets import get_sheet


class DealRepository:
    def exists(self, deal: Deal) -> bool:
        sheet = get_sheet()

        link_column = sheet.find("link_item").col
        links = sheet.col_values(link_column)

        return deal.link_item in links