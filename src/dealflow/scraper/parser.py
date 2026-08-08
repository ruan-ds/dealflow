import re

from .ai_coupon_parser import (
    extract_coupons_from_message
)
from dealflow.annotation import Deal
from dealflow.config import now_sp


class Parser:
    def normalize(self, text: str) -> str:
        text = text.lower()

        # remove markdown telegram
        text = re.sub(r"[*_~`]", "", text)

        # remove emojis
        text = re.sub(
            r"[\U00010000-\U0010ffff]",
            "",
            text,
            flags=re.UNICODE,
        )

        # normaliza espaços sem destruir linhas
        text = re.sub(r"[ \t]+", " ", text)

        # limpa linhas vazias excessivas
        text = re.sub(r"\n\s*\n+", "\n\n", text)

        return text.strip()

    def extract_name(
        self,
        text: str,
        keywords: list[str],
    ) -> str | None:
        for line in text.splitlines():
            line = line.strip()

            if not line:
                continue

            for keyword in keywords:
                if keyword.lower() in line:
                    return line

        return None

  
    def extract_price(self, text: str) -> str | None:
        text = re.sub(r"\s+", "", text)

        match = re.search(
            r"r(?:\$|s)([\d.,]+)",
            text,
            flags=re.IGNORECASE,
        )

        if not match:
            return None

        return match.group(1).replace(".", "")
    

    def extract_link(self, text: str) -> str | None:
        markdown_match = re.search(
            r"\[https?://[^\]]+\]\((https?://[^)]+)\)",
            text,
        )

        if markdown_match:
            return markdown_match.group(1)

        match = re.search(
            r"https?://\S+",
            text,
        )

        if not match:
            return None

        link = match.group(0)

        link = re.sub(
            r"\(anuncio\).*",
            "",
            link,
            flags=re.IGNORECASE,
        )

        return link.rstrip(
            ".,;:!?)]}>`*_"
        )

    def build_deal(
        self,
        *,
        message: str,
        origem: str,
        keywords: list[str],
    ) -> Deal | None:
        normalized = self.normalize(message)

        nome = self.extract_name(
            normalized,
            keywords,
        )

        preco = self.extract_price(normalized)

        link = self.extract_link(message)

        cupons = extract_coupons_from_message(message)
        cupom = ", ".join(cupons) if cupons else None

        if nome is None or preco is None or link is None:
            return None

        return Deal(
            nome=nome,
            preco=preco,
            cupom=cupom,
            data=now_sp(),
            link_item=link,
            link_cupom=None,
            descricao=message,
            origem=origem,
        )