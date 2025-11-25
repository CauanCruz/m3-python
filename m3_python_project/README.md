# m3_python

Biblioteca criada para o **Projeto M3** da disciplina _Introdução à Programação em Python_ (UNIVALI).

**Autor:** Cauan

## O que faz
Conjunto de utilitários simples para manipulação de strings e limpeza de texto:
- conversões (snake_case, camelCase)
- remoção de acentos
- extração de apenas números

## Instalação (quando publicado no Test PyPI)
```bash
pip install -i https://test.pypi.org/simple/ m3-python
```

> Durante testes locais, você pode instalar com:
```bash
pip install -e .
```

## Quickstart
```python
from m3_python import to_snake_case, remove_accents, only_numbers

print(to_snake_case("Olá Mundo 123"))     # -> 'ola_mundo_123'
print(remove_accents("ação"))             # -> 'acao'
print(only_numbers("Tel: (48) 9999-1111"))# -> '4899991111'
```

## Estrutura do repositório
```
m3_python_project/
├── src/m3_python/
│   ├── __init__.py
│   ├── textutils.py
│   └── clean.py
├── README.md
├── LICENSE
├── pyproject.toml
└── MANIFEST.in
```

## Publicação (resumo)
1. Gerar o build: `python -m build`
2. Enviar para Test PyPI: `twine upload -r testpypi dist/*`
3. Instalar via pip usando o índice do Test PyPI.
