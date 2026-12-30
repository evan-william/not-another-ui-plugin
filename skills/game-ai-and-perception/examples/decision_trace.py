"""Trace a sample game agent policy using only the actor's known facts."""

from dataclasses import asdict, dataclass
import json


SWITCH_MARGIN = 10
FACT_LIFETIMES = {"ally": 2, "cargo": 4, "damage-direction": 2, "hazard": 5, "enemy": 1}


@dataclass(frozen=True)
class Fact:
    kind: str
    subject: str
    observed_tick: int
    source: str


@dataclass(frozen=True)
class Scenario:
    name: str
    role: str
    hp: int
    tick: int = 10
    observations: tuple[Fact, ...] = ()
    reports: tuple[Fact, ...] = ()
    allowed_targets: frozenset[str] = frozenset()
    current: tuple[str, str] | None = None


@dataclass(frozen=True)
class Choice:
    action: str
    subject: str
    score: int
    reason: str
    tell: str
    counter: str

    @property
    def key(self):
        return self.action, self.subject


def choose(scenario: Scenario) -> dict:
    facts = {}
    for fact in (*scenario.observations, *scenario.reports):
        age = scenario.tick - fact.observed_tick
        key = (fact.kind, fact.subject)
        if not 0 <= age <= FACT_LIFETIMES[fact.kind]:
            continue
        if key not in facts or fact.observed_tick > facts[key].observed_tick:
            facts[key] = fact

    choices = [
        Choice("advance", "exit route", 20, "No higher-priority objective is known.",
               "Route marker", "Block the current route"),
    ]
    rejected = []
    low_hp = scenario.hp <= 30
    if low_hp:
        choices.append(
            Choice("withdraw", "exit route", 65, "Health is at or below 30%.",
                   "Exit marker", "Force a route change"),
        )

    for fact in facts.values():
        subject = fact.subject
        if fact.kind == "ally" and scenario.role == "escort":
            choices.append(
                Choice("guard", subject, 84, "A nearby ally needs protection.",
                       "Guard stance next to the ally", "Interrupt the connection to the ally"),
            )
        elif fact.kind == "cargo" and scenario.role == "courier":
            choices.append(
                Choice("collect-and-leave" if low_hp else "collect", subject, 78,
                       "The courier observed reachable cargo.",
                       "Cargo marker followed by an exit marker" if low_hp else "Cargo marker",
                       "Reroute the courier or block access to the cargo"),
            )
        elif fact.kind == "damage-direction" and scenario.role == "driver":
            choices.append(
                Choice("seek-cover", subject, 95, "Recent damage exposed a direction.",
                       "Direction cue and movement tell", "Remove the nearby shelter"),
            )
        elif fact.kind == "hazard" and scenario.role == "worker":
            choices.append(
                Choice("inspect-hazard", subject, 82, "The worker has fresh evidence of an obstruction.",
                       "Hazard marker and inspection cue", "Clear or bypass the obstruction"),
            )
        elif fact.kind == "enemy":
            if subject in scenario.allowed_targets:
                choices.append(
                    Choice("strike", subject, 70, "A known target passes the action validator.",
                           "Target marker and windup", "Break target eligibility before commit"),
                )
            else:
                rejected.append({"action": "strike", "subject": subject,
                                 "reason": "The shared action validator rejected this target."})

    ranked = sorted(choices, key=lambda choice: (-choice.score, choice.key))
    winner = ranked[0]
    current = next((choice for choice in ranked if choice.key == scenario.current), None)
    explanation = "Highest eligible score."
    if current and winner.key != current.key and winner.score - current.score < SWITCH_MARGIN:
        winner = current
        explanation = "Current choice remains eligible and the lead is below the switch margin."
    elif scenario.current and current is None:
        explanation = "The previous choice is no longer eligible."

    return {
        "scenario": scenario.name,
        "tick": scenario.tick,
        "actor": scenario.role,
        "known_facts": [asdict(fact) for fact in facts.values()],
        "candidates": [asdict(choice) for choice in ranked],
        "rejected": rejected,
        "selected": asdict(winner),
        "selection_reason": explanation,
    }


CASES = (
    Scenario("escort protecting a teammate", "escort", 25,
             observations=(Fact("ally", "navigator", 10, "sight"),)),
    Scenario("low-health courier sees cargo", "courier", 25,
             observations=(Fact("cargo", "sealed parcel", 10, "sight"),)),
    Scenario("racer takes damage from an unseen source", "driver", 55,
             observations=(Fact("damage-direction", "left lane", 10, "damage cue"),)),
    Scenario("worker sees a route hazard", "worker", 70,
             observations=(Fact("hazard", "blocked junction", 9, "observed obstruction"),)),
    Scenario("worker receives no hazard information", "worker", 70),
)


if __name__ == "__main__":
    print(json.dumps([choose(scenario) for scenario in CASES], indent=2))
