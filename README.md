# Benchmark de ordenação (TDD)

## Preparar (Python 3.10+, gcc e git)
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -e ".[dev]"
    git init
    pre-commit install

## Estrutura
    bench/              interfaces Python (a implementar)
    c/include/bench.h   contrato do código C
    c/src/              um .c por algoritmo, lista, comparar e main (vazios)
    tests/unit/         Python isolado
    tests/integration/  testes C (via pytest) e Python + C
    tests/c/            asserções em C

## Ciclo
1. Escolha um arquivo de teste e tire o `pytestmark` pendente.
2. `pytest -m "not pendente"`: veja falhar (vermelho).
3. Implemente o mínimo (verde) e refatore.
4. `git commit`: roda ruff, mypy e typeguard.

`pytest` sem filtro mostra tudo o que falta.

## Ordem sugerida
modelos, config, gerador, experimento, relatorio; no C: comparar, lista,
um algoritmo por vez, main.c e por fim test_programa_c.py.

Nos testes parametrizados de ordenação, use `-k insertion` para focar em um algoritmo.
Para eles não travarem o commit enquanto faltam os outros, mantenha em ALGORITMOS
(test_c_unit.py) só os que já entraram no ciclo.
