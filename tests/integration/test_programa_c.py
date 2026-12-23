import shutil
from pathlib import Path

import pytest

from bench.config import ESTRUTURAS, Configuracao
from bench.gerador import Aleatorio
from bench.programa_c import ProgramaC

pytestmark = [pytest.mark.pendente, pytest.mark.skipif(not shutil.which("gcc"), reason="sem gcc")]


@pytest.fixture
def programa(tmp_path: Path) -> ProgramaC:
    p = ProgramaC(Configuracao(pasta_saida=tmp_path))
    p.compilar()
    return p


def test_listar(programa: ProgramaC) -> None:
    assert set(programa.algoritmos()) == {"bubble", "insertion", "selection", "quick", "merge"}


@pytest.mark.parametrize("estrutura", ESTRUTURAS)
def test_medir(programa: ProgramaC, tmp_path: Path, estrutura: str) -> None:
    Aleatorio("tempo").salvar(tmp_path / "e.txt", 100, 1)
    m = programa.medir("merge", estrutura, tmp_path / "e.txt")
    assert m.tempo_ns > 0
    assert m.comparacoes > 0


def test_algoritmo_desconhecido(programa: ProgramaC, tmp_path: Path) -> None:
    (tmp_path / "e.txt").write_text("0 1 1 1\n")
    with pytest.raises(RuntimeError):
        programa.medir("bogo", "vetor", tmp_path / "e.txt")
