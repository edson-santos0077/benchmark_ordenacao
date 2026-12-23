from typing import Any

import pytest

from bench.config import Configuracao

pytestmark = pytest.mark.pendente


def test_padrao_e_valido() -> None:
    Configuracao().validar()


@pytest.mark.parametrize(
    "campos",
    [
        {"repeticoes": 0},
        {"tamanhos": []},
        {"tamanhos": [0]},
        {"tamanhos": [100001]},
        {"criterio": "nome"},
        {"tipos": ["outro"]},
        {"estruturas": ["arvore"]},
    ],
)
def test_rejeita_invalido(campos: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        Configuracao(**campos).validar()
