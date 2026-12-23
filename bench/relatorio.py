from pathlib import Path

import pandas as pd


class Relatorio:
    def __init__(self, csv_bruto: Path) -> None:
        self.csv_bruto = csv_bruto

    def resumo(self) -> pd.DataFrame:
        """Agrupa por tipo, estrutura, algoritmo e n: media_ms, desvio_ms, comparacoes.
        Grava resumo.csv ao lado do CSV bruto."""
        raise NotImplementedError

    def graficos(self) -> None:
        """Grava tempo_<tipo>.png e .pdf ao lado do CSV bruto."""
        raise NotImplementedError
