"""Les scripts trouvent les captures par rapport au dépôt, pas à un disque."""

import re
from pathlib import Path

import pytest

SCRIPTS = sorted((Path(__file__).resolve().parents[1] / "scripts").glob("*.py"))


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_aucun_chemin_absolu_dans_le_code(script: Path) -> None:
    """Régression : déplacer le dossier de travail cassait les deux bancs."""
    assert not re.search(r"""Path\(r?["'][A-Za-z]:""", script.read_text(encoding="utf-8"))
