import re
from unicodedata import normalize

def to_snake_case(s: str) -> str:
    """Converte 'Hello World' -> 'hello_world'"""
    if not isinstance(s, str):
        raise TypeError("entrada deve ser string")
    s = normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^\w\s-]", "", s).strip().lower()
    s = re.sub(r"[-\s]+", "_", s)
    return s

def to_camel_case(s: str) -> str:
    """Converte 'hello world' -> 'helloWorld'"""
    if not isinstance(s, str):
        raise TypeError("entrada deve ser string")
    s = normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    parts = re.split(r"[\s_-]+", s.strip().lower())
    if not parts:
        return ""
    return parts[0] + "".join(p.capitalize() for p in parts[1:])
