import csv
from pathlib import Path

import pytest

from bench.config import Configuracao
from bench.experimento import CAMPOS, Experimento
from bench.modelos import Medicao

pytestmark = pytest.mark.pendente


class ProgramaFalso:
    def __init__(self) -> None:
        self.compilado = False
        self.entradas: list[str] = []

    def compilar(self) -> None:
        self.compilado = True

    def algoritmos(self) -> list[str]:
        return ["a", "b"]

    def medir(self, algoritmo: str, estrutura: str, entrada: Path) -> Medicao:
        self.entradas.append(entrada.read_text())
        return Medicao(10, 2)


def test_executar(tmp_path: Path) -> None:
    config = Configuracao(
        tamanhos=[5], tipos=["aleatorio"], repeticoes=2, pasta_saida=tmp_path / "r"
    )
    programa = ProgramaFalso()
    with Experimento(config, programa).executar().open(newline="") as f:
        linhas = list(csv.DictReader(f))

    assert programa.compilado
    assert len(linhas) == 2 * 2 * 2  # seeds x algoritmos x estruturas
    assert list(linhas[0]) == CAMPOS
    assert [r["seed"] for r in linhas] == ["1"] * 4 + ["2"] * 4
    # mesma seed: mesma entrada para todos
    assert len(set(programa.entradas[:4])) == 1
    assert programa.entradas[0] != programa.entradas[4]
