import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from epi_db import EpiDatabase

def test_roundtrip(tmp_path):
    with EpiDatabase(tmp_path/"t.db") as db:
        db.add_survey("hypertension", 2026, 250, 1000, region="Qingdao")
        assert db.prevalence("hypertension", 2026, "Qingdao") == 25.0
        db.add_survey("hypertension", 2026, 300, 1000, region="Qingdao")  # upsert
        assert db.prevalence("hypertension", 2026, "Qingdao") == 30.0
        assert len(db.list_surveys(2026)) == 1
