from dataclasses import dataclass
from datetime import datetime


@dataclass
class Deal:
    nome: str
    preco: float | None
    cupom: str | None
    data: datetime
    link_item: str
    link_cupom: str | None
    descricao: str
    origem: str
    id: str | None = None
    enviado: bool = False