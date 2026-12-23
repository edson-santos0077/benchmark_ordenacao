import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest

from bench.config import ESTRUTURAS, RAIZ

pytestmark = pytest.mark.pendente
ALGORITMOS = ["bubble", "insertion", "selection", "quick", "merge"]


def rodar(programa: Path, *args: str) -> None:
    r = subprocess.run([str(programa), *args], capture_output=True, text=True, timeout=10)
    assert r.returncode == 0, r.stderr


@pytest.mark.parametrize("nome", ["comparar", "lista"])
def test_modulo(compilar_c: Callable[..., Path], nome: str) -> None:
    rodar(compilar_c(RAIZ / "tests" / "c" / f"test_{nome}.c"))


@pytest.mark.parametrize("estrutura", ESTRUTURAS)
@pytest.mark.parametrize("algoritmo", ALGORITMOS)
def test_ordenacao(compilar_c: Callable[..., Path], algoritmo: str, estrutura: str) -> None:
    rodar(compilar_c(RAIZ / "tests" / "c" / "test_ordenacao.c"), algoritmo, estrutura)
