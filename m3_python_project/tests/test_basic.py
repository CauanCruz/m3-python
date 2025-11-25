from m3_python import to_snake_case, remove_accents, only_numbers


def test_examples():
    assert to_snake_case('Olá Mundo') == 'ola_mundo'
    assert remove_accents('ação') == 'acao'
    assert only_numbers('Tel: 9999-1111') == '99991111'
