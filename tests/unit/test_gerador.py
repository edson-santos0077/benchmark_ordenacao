from pathlib import Path

import pytest

from bench.gerador import GERADORES, Aleatorio

pytestmark = pytest.mark.pendente


def test_mesma_seed_mesma_entrada() -> None:
    assert Aleatorio("tempo").gerar(50, 1) == Aleatorio("tempo").gerar(50, 1)


def test_seeds_diferentes() -> None:
    assert Aleatorio("tempo").gerar(50, 1) != Aleatorio("tempo").gerar(50, 2)


@pytest.mark.parametrize("tipo", GERADORES)
def test_ids_unicos(tipo: str) -> None:
    dados = GERADORES[tipo]("tempo").gerar(50, 1)
    assert sorted(r.id for r in dados) == list(range(50))


@pytest.mark.parametrize("criterio", ["tempo", "frete", "avaliacao"])
@pytest.mark.parametrize(("tipo", "reverso"), [("ordenado", False), ("inverso", True)])
def test_ordem(tipo: str, reverso: bool, criterio: str) -> None:
    chaves = [r.chave(criterio) for r in GERADORES[tipo](criterio).gerar(50, 1)]
    assert chaves == sorted(chaves, reverse=reverso)


def test_salvar(tmp_path: Path) -> None:
    gerador = Aleatorio("tempo")
    gerador.salvar(tmp_path / "e.txt", 10, 3)
    linhas = (tmp_path / "e.txt").read_text().splitlines()
    esperado = [f"{r.id} {r.tempo} {r.frete} {r.avaliacao}" for r in gerador.gerar(10, 3)]
    assert linhas == esperado
