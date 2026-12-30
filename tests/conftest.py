from pathlib import Path
import pytest
from elo.matches import load_rounds

DATA_PATH = Path(__file__).parent.parent / "data" / "premier-league-2024-25.json"

@pytest.fixture
def rounds():
    return load_rounds(DATA_PATH)