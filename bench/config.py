from dataclasses import dataclass, field
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CRITERIOS = ("tempo", "frete", "avaliacao")
TIPOS = ("aleatorio", "ordenado", "inverso")
ESTRUTURAS = ("vetor", "lista")


@dataclass
class Configuracao:
    tamanhos: list[int] = field(default_factory=lambda: [100, 1000, 10000])
    tipos: list[str] = field(default_factory=lambda: list(TIPOS))
    estruturas: list[str] = field(default_factory=lambda: list(ESTRUTURAS))
    criterio: str = "tempo"
    repeticoes: int = 100
    timeout_s: int = 60
    compilador: str = "gcc"
    flags: list[str] = field(default_factory=lambda: ["-O2", "-std=c11", "-Wall", "-Wextra"])
    pasta_c: Path = RAIZ / "c"
    pasta_saida: Path = RAIZ / "resultados"

    def validar(self) -> None:
        """Levanta ValueError se algum campo for inválido."""
        raise NotImplementedError
