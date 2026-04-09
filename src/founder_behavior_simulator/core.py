"""Core rule-based simulation logic for founder behavior scenarios."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


PROFILE_BASELINES: dict[str, dict[str, int]] = {
    "adhd_style": {"decision_speed": 8, "risk_tolerance": 7, "focus_stability": 4},
    "neurotypical_style": {"decision_speed": 6, "risk_tolerance": 5, "focus_stability": 7},
}


@dataclass
class SimulationResult:
    """Structured simulation output for one scenario run."""

    profile: str
    scenario_name: str
    likely_actions: list[str]
    rationale: list[str]

    def to_dict(self) -> dict[str, Any]:
        """Return JSON-serializable output."""
        return asdict(self)


def simulate_behavior(profile: str, scenario: dict[str, Any]) -> SimulationResult:
    """Simulate likely actions using explicit profile and scenario signals."""
    baseline = PROFILE_BASELINES.get(profile, PROFILE_BASELINES["neurotypical_style"])
    uncertainty = int(scenario.get("uncertainty", 5))
    time_pressure = int(scenario.get("time_pressure", 5))
    runway_weeks = int(scenario.get("cash_runway_weeks", 24))

    likely_actions: list[str] = []
    rationale: list[str] = []

    if baseline["decision_speed"] + time_pressure >= 12:
        likely_actions.append("make a fast directional decision with limited deliberation")
        rationale.append("high combined decision-speed and time-pressure signal")
    else:
        likely_actions.append("request more information before committing")
        rationale.append("moderate speed and pressure allow additional analysis")

    if baseline["risk_tolerance"] + uncertainty >= 12:
        likely_actions.append("accept higher-variance experiment to gain learning speed")
        rationale.append("higher risk tolerance under uncertainty conditions")
    else:
        likely_actions.append("select lower-variance option to preserve stability")
        rationale.append("conservative posture under current uncertainty")

    if runway_weeks <= 12:
        likely_actions.append("prioritize immediate revenue or burn reduction")
        rationale.append("short runway constraint dominates strategic optionality")

    return SimulationResult(
        profile=profile,
        scenario_name=str(scenario.get("scenario_name", "unnamed_scenario")),
        likely_actions=likely_actions,
        rationale=rationale,
    )
