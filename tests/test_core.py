"""Basic tests for founder behavior simulation."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from founder_behavior_simulator.core import simulate_behavior


def test_simulate_behavior_returns_structured_output() -> None:
    scenario = {"scenario_name": "pricing_pivot", "uncertainty": 8, "time_pressure": 7, "cash_runway_weeks": 10}
    result = simulate_behavior("adhd_style", scenario)
    assert result.profile == "adhd_style"
    assert result.scenario_name == "pricing_pivot"
    assert len(result.likely_actions) >= 1
    assert len(result.rationale) >= 1
