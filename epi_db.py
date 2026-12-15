"""SQLite storage for anonymised survey aggregates.

Only aggregate counts are stored (no personal records): each row is one
survey/stratum with cases and population, so prevalence/incidence can be
recomputed and audited later.
"""
from __future__ import annotations
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS surveys (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    region TEXT NOT NULL DEFAULT '',
    year INTEGER NOT NULL,
    cases INTEGER NOT NULL CHECK (cases >= 0),
    population INTEGER NOT NULL CHECK (population > 0 AND cases <= population),
    note TEXT NOT NULL DEFAULT '',
    UNIQUE(name, region, year)
);
CREATE INDEX IF NOT EXISTS idx_surveys_year ON surveys(year);
"""

class EpiDatabase:
    def __init__(self, path: str | Path = "epi.db"):
        self.conn = sqlite3.connect(str(path))
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)

    def add_survey(self, name, year, cases, population, region="", note=""):
        cur = self.conn.execute(
            "INSERT INTO surveys(name,region,year,cases,population,note) VALUES(?,?,?,?,?,?) "
            "ON CONFLICT(name,region,year) DO UPDATE SET cases=excluded.cases,"
            "population=excluded.population,note=excluded.note",
            (name, region, int(year), int(cases), int(population), note))
        self.conn.commit(); return cur.lastrowid

    def prevalence(self, name, year, region=""):
        row = self.conn.execute(
            "SELECT cases,population FROM surveys WHERE name=? AND year=? AND region=?",
            (name, int(year), region)).fetchone()
        if row is None: raise KeyError(f"no survey {name!r} {year} {region!r}")
        return row["cases"]/row["population"]*100

    def list_surveys(self, year=None):
        q = "SELECT * FROM surveys"; args = ()
        if year is not None: q += " WHERE year=?"; args = (int(year),)
        return [dict(r) for r in self.conn.execute(q+" ORDER BY year,name,region", args)]

    def close(self): self.conn.close()
    def __enter__(self): return self
    def __exit__(self, *exc): self.close()
