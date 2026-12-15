import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pytest
from epi_toolkit import *

def test_bmi(): assert bmi(70, 1.75) == pytest.approx(22.857, abs=1e-3)
def test_incidence(): assert incidence_rate(50, 10000) == 5.0
def test_prevalence(): assert prevalence(25, 200) == 12.5
def test_rr():
    r = risk_ratio(20, 80, 10, 90)
    assert r["risk_ratio"] == pytest.approx(2.0)
    assert r["ci_low"] < 2.0 < r["ci_high"]
def test_or(): assert odds_ratio(20, 80, 10, 90)["odds_ratio"] == pytest.approx(2.25)
def test_screening():
    assert sensitivity(90, 10) == 0.9
    assert specificity(80, 20) == 0.8
    assert ppv(90, 20) == pytest.approx(0.818, abs=1e-3)
    assert npv(80, 10) == pytest.approx(0.889, abs=1e-3)
def test_sample_size():
    assert sample_size_proportion(0.5, 0.05) == 385
    assert sample_size_proportion(0.5, 0.05, population=1000) < 385
def test_nnt(): assert number_needed_to_treat(0.20, 0.15) == pytest.approx(20)
def test_validation():
    with pytest.raises(ValueError): bmi(70, 0)
    with pytest.raises(ValueError): prevalence(300, 200)
