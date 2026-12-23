from dataclasses import dataclass


@dataclass(frozen=True)
class Restaurante:
    id: int
    tempo: int  # minutos
    frete: int  # centavos
    avaliacao: int  # 0 a 50

    def chave(self, criterio: str) -> int:
        """Menor vem primeiro; na avaliação, a maior nota vem primeiro."""
        raise NotImplementedError


@dataclass(frozen=True)
class Medicao:
    tempo_ns: int
    comparacoes: int

    @classmethod
    def de_texto(cls, saida: str) -> "Medicao":
        """Lê "tempo_ns comparacoes"; levanta ValueError se o formato for outro."""
        raise NotImplementedError
