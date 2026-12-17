@'
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

os.environ.setdefault("DATABASE_URL", "sqlite://")
os.environ.setdefault("JWT_SECRET", "chave-de-teste")

from app.main import engine, saude


class ConexaoSimulada:
    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def execute(self, comando):
        assert str(comando) == "SELECT 1"


def test_saude_retorna_ok(monkeypatch):
    monkeypatch.setattr(
        engine,
        "connect",
        lambda: ConexaoSimulada()
    )

    resultado = saude()

    assert resultado == {"ok": True}
'@ | Set-Content -Encoding utf8 .\tests\test_main.py