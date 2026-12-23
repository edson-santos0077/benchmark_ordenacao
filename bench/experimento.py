from pathlib import Path

from bench.config import Configuracao
from bench.programa_c import Programa

CAMPOS = ["seed", "tipo", "n", "algoritmo", "estrutura", "tempo_ns", "comparacoes"]


class Experimento:
    def __init__(self, config: Configuracao, programa: Programa) -> None:
        self.config = config
        self.programa = programa

    def executar(self) -> Path:
        """Compila, percorre seed > tipo > n > algoritmo > estrutura e grava bruto.csv."""
        raise NotImplementedError
