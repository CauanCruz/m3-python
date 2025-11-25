import re
from unicodedata import normalize

def remove_accents(s: str) -> str:
    """Remove acentos: 'ação' -> 'acao'"""
    if not isinstance(s, str):
        raise TypeError("entrada deve ser string")
    return normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")

def only_numbers(s: str) -> str:
    """Retorna somente os dígitos: 'Tel: 9999-1111' -> '99991111'"""
    if not isinstance(s, str):
        raise TypeError("entrada deve ser string")
    return re.sub(r"\D+", "", s)
