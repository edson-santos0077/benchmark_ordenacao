from pathlib import Path

import pytest

from bench.relatorio import Relatorio

pytestmark = pytest.mark.pendente


@pytest.fixture
def bruto(tmp_path: Path) -> Path:
    caminho = tmp_path / "bruto.csv"
    caminho.write_text(
        "seed,tipo,n,algoritmo,estrutura,tempo_ns,comparacoes\n"
        "1,aleatorio,100,merge,vetor,1000000,500\n"
        "2,aleatorio,100,merge,vetor,3000000,700\n"
    )
    return caminho


def test_resumo(bruto: Path) -> None:
    linha = Relatorio(bruto).resumo().iloc[0]
    assert linha["media_ms"] == pytest.approx(2.0)
    assert linha["desvio_ms"] == pytest.approx(2**0.5)
    assert linha["comparacoes"] == pytest.approx(600)
    assert (bruto.parent / "resumo.csv").exists()


def test_graficos(bruto: Path) -> None:
    Relatorio(bruto).graficos()
    assert (bruto.parent / "tempo_aleatorio.png").stat().st_size > 0
    assert (bruto.parent / "tempo_aleatorio.pdf").stat().st_size > 0
