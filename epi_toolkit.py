"""EpiToolkit: small, dependency-free epidemiology calculators.

For students and public-health practitioners. Every function validates its
inputs and returns plain floats/dicts so results are easy to audit.
"""
from __future__ import annotations
import math
from statistics import NormalDist

__version__ = "1.0.0"
__all__ = ["bmi","incidence_rate","prevalence","risk_ratio","odds_ratio",
           "sensitivity","specificity","ppv","npv","sample_size_proportion",
           "number_needed_to_treat"]

def _positive(name, value):
    if value <= 0: raise ValueError(f"{name} must be > 0")
def _nonnegative(name, value):
    if value < 0: raise ValueError(f"{name} must be >= 0")

def bmi(weight_kg: float, height_m: float) -> float:
    _positive("weight_kg", weight_kg); _positive("height_m", height_m)
    return weight_kg / height_m ** 2

def incidence_rate(new_cases: float, person_time: float, per: float = 1000) -> float:
    _nonnegative("new_cases", new_cases); _positive("person_time", person_time); _positive("per", per)
    return new_cases / person_time * per

def prevalence(existing_cases: float, population: float, per: float = 100) -> float:
    _nonnegative("existing_cases", existing_cases); _positive("population", population)
    if existing_cases > population: raise ValueError("existing_cases cannot exceed population")
    return existing_cases / population * per

def _ci(log_value: float, se: float, confidence: float = 0.95):
    if not 0 < confidence < 1: raise ValueError("confidence must be between 0 and 1")
    z = NormalDist().inv_cdf(0.5 + confidence / 2)
    return math.exp(log_value - z * se), math.exp(log_value + z * se)

def risk_ratio(a: float, b: float, c: float, d: float, confidence: float = 0.95) -> dict:
    """2x2 table: exposed a/(a+b), unexposed c/(c+d). Returns RR + CI."""
    for n, v in zip("abcd", (a,b,c,d)): _nonnegative(n, v)
    if a == 0 or c == 0: raise ValueError("a and c must be > 0 for a finite risk ratio")
    rr = (a/(a+b)) / (c/(c+d))
    se = math.sqrt(1/a - 1/(a+b) + 1/c - 1/(c+d))
    lo, hi = _ci(math.log(rr), se, confidence)
    return {"risk_ratio": rr, "ci_low": lo, "ci_high": hi, "confidence": confidence}

def odds_ratio(a: float, b: float, c: float, d: float, confidence: float = 0.95) -> dict:
    for n, v in zip("abcd", (a,b,c,d)): _positive(n, v)
    or_ = (a*d)/(b*c)
    se = math.sqrt(1/a + 1/b + 1/c + 1/d)
    lo, hi = _ci(math.log(or_), se, confidence)
    return {"odds_ratio": or_, "ci_low": lo, "ci_high": hi, "confidence": confidence}

def sensitivity(tp: float, fn: float) -> float:
    _nonnegative("tp", tp); _nonnegative("fn", fn); _positive("tp+fn", tp+fn)
    return tp/(tp+fn)
def specificity(tn: float, fp: float) -> float:
    _nonnegative("tn", tn); _nonnegative("fp", fp); _positive("tn+fp", tn+fp)
    return tn/(tn+fp)
def ppv(tp: float, fp: float) -> float:
    _nonnegative("tp", tp); _nonnegative("fp", fp); _positive("tp+fp", tp+fp)
    return tp/(tp+fp)
def npv(tn: float, fn: float) -> float:
    _nonnegative("tn", tn); _nonnegative("fn", fn); _positive("tn+fn", tn+fn)
    return tn/(tn+fn)

def sample_size_proportion(p: float, margin: float, confidence: float = 0.95,
                           population: float | None = None) -> int:
    """Sample size to estimate a proportion, optional finite-population correction."""
    if not 0 < p < 1: raise ValueError("p must be between 0 and 1")
    _positive("margin", margin)
    if not 0 < confidence < 1: raise ValueError("confidence must be between 0 and 1")
    z = NormalDist().inv_cdf(0.5 + confidence/2)
    n = z*z*p*(1-p)/(margin*margin)
    if population is not None:
        _positive("population", population)
        n = n / (1 + (n-1)/population)
    return math.ceil(n)

def number_needed_to_treat(control_risk: float, treated_risk: float) -> float:
    for n, v in (("control_risk", control_risk), ("treated_risk", treated_risk)):
        if not 0 <= v <= 1: raise ValueError(f"{n} must be between 0 and 1")
    arr = control_risk - treated_risk
    if arr == 0: raise ValueError("absolute risk reduction is zero; NNT is undefined")
    return 1/arr
