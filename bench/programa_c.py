from pathlib import Path
from typing import Protocol

from bench.config import Configuracao
from bench.modelos import Medicao


class Programa(Protocol):
    """O que o Experimento precisa; os testes usam um dublê."""

    def compilar(self) -> None: ...

    def algoritmos(self) -> list[str]: ...

    def medir(self, algoritmo: str, estrutura: str, entrada: Path) -> Medicao: ...


class ProgramaC:
    def __init__(self, config: Configuracao) -> None:
        self.config = config
        self.executavel = config.pasta_saida / "bench.exe"

    def compilar(self) -> None:
        """Compila pasta_c/src/*.c; levanta RuntimeError se falhar."""
        raise NotImplementedError

    def algoritmos(self) -> list[str]:
        """Saída de `bench --listar`."""
        raise NotImplementedError

    def medir(self, algoritmo: str, estrutura: str, entrada: Path) -> Medicao:
        """`bench alg estrutura criterio arquivo`; RuntimeError se retornar erro."""
        raise NotImplementedError
