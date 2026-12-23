import pytest

from bench.modelos import Medicao, Restaurante

pytestmark = pytest.mark.pendente


@pytest.mark.parametrize(
    ("criterio", "esperado"), [("tempo", 30), ("frete", 500), ("avaliacao", -45)]
)
def test_chave(criterio: str, esperado: int) -> None:
    assert Restaurante(1, 30, 500, 45).chave(criterio) == esperado


def test_medicao_de_texto() -> None:
    assert Medicao.de_texto("120 7\n") == Medicao(120, 7)


@pytest.mark.parametrize("saida", ["", "120", "a b", "1 2 3"])
def test_medicao_formato_invalido(saida: str) -> None:
    with pytest.raises(ValueError):
        Medicao.de_texto(saida)
