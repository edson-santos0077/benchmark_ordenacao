from bench.config import Configuracao
from bench.experimento import Experimento
from bench.programa_c import ProgramaC
from bench.relatorio import Relatorio


def main() -> None:
    config = Configuracao()
    config.validar()
    csv_bruto = Experimento(config, ProgramaC(config)).executar()
    Relatorio(csv_bruto).graficos()


if __name__ == "__main__":
    main()
