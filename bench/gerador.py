from abc import ABC, abstractmethod
from pathlib import Path

from bench.modelos import Restaurante


class Gerador(ABC):
    """Mesma (seed, n) produz sempre a mesma entrada."""

    def __init__(self, criterio: str) -> None:
        self.criterio = criterio

    def gerar(self, n: int, seed: int) -> list[Restaurante]:
        """n restaurantes com ids 0..n-1, já passados por organizar()."""
        raise NotImplementedError

    def salvar(self, caminho: Path, n: int, seed: int) -> None:
        """Uma linha por restaurante: "id tempo frete avaliacao"."""
        raise NotImplementedError

    @abstractmethod
    def organizar(self, dados: list[Restaurante]) -> list[Restaurante]: ...


class Aleatorio(Gerador):
    def organizar(self, dados: list[Restaurante]) -> list[Restaurante]:
        raise NotImplementedError


class Ordenado(Gerador):
    def organizar(self, dados: list[Restaurante]) -> list[Restaurante]:
        raise NotImplementedError


class Inverso(Gerador):
    def organizar(self, dados: list[Restaurante]) -> list[Restaurante]:
        raise NotImplementedError


GERADORES: dict[str, type[Gerador]] = {
    "aleatorio": Aleatorio,
    "ordenado": Ordenado,
    "inverso": Inverso,
}
