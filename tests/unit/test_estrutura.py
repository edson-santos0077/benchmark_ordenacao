import importlib

import pytest


@pytest.mark.parametrize(
    "modulo", ["config", "modelos", "gerador", "programa_c", "experimento", "relatorio"]
)
def test_modulo_importa(modulo: str) -> None:
    assert importlib.import_module(f"bench.{modulo}")
