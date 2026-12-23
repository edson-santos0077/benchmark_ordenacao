import shutil
import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent  # sem importar bench antes do typeguard


@pytest.fixture
def compilar_c(tmp_path: Path) -> Callable[..., Path]:
    """Compila os fontes dados junto com c/src (sem o main.c, salvo com_main)."""
    if shutil.which("gcc") is None:
        pytest.skip("gcc não encontrado")

    def _compilar(*testes: Path, com_main: bool = False) -> Path:
        fontes = [p for p in (RAIZ / "c" / "src").glob("*.c") if com_main or p.name != "main.c"]
        saida = tmp_path / "programa.exe"
        cmd = ["gcc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-g"]
        cmd += ["-I", str(RAIZ / "c" / "include"), "-I", str(RAIZ / "tests" / "c")]
        cmd += [str(p) for p in (*testes, *fontes)] + ["-o", str(saida)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        return saida

    return _compilar
