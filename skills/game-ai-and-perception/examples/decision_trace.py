"""Trace a small fictional dungeon policy using only the actor's known facts."""

from dataclasses import asdict, dataclass
import json


SWITCH_MARGIN = 10
FACT_LIFETIMES = {"ally": 2, "loot": 4, "damage-direction": 2, "trap": 5, "enemy": 1}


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
        if fact.kind == "ally" and scenario.role == "knight":
            choices.append(
                Choice("guard", subject, 84, "A nearby ally needs protection.",
                       "Guard stance next to the ally", "Interrupt the connection to the ally"),
            )
        elif fact.kind == "loot" and scenario.role == "rogue":
            choices.append(
                Choice("loot-and-leave" if low_hp else "loot", subject, 78,
                       "The rogue noticed reachable loot.",
                       "Loot marker followed by an exit marker" if low_hp else "Loot marker",
                       "Move the reward or block its access"),
            )
        elif fact.kind == "damage-direction" and scenario.role == "mage":
            choices.append(
                Choice("seek-cover", subject, 95, "Recent damage exposed a direction.",
                       "Direction cue and movement tell", "Remove the nearby shelter"),
            )
        elif fact.kind == "trap" and scenario.role == "rogue":
            choices.append(
                Choice("disarm", subject, 82, "The rogue knows this mechanism can fire.",
                       "Mechanism marker and inspection tell", "Interrupt the inspection"),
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
    Scenario("low-health knight with mage", "knight", 25,
             observations=(Fact("ally", "mage", 10, "sight"),)),
    Scenario("low-health rogue with loot", "rogue", 25,
             observations=(Fact("loot", "rune chest", 10, "sight"),)),
    Scenario("mage takes a hit from an unseen archer", "mage", 55,
             observations=(Fact("damage-direction", "north passage", 10, "damage cue"),)),
    Scenario("rogue saw a trap fire", "rogue", 70,
             observations=(Fact("trap", "chime plate", 9, "witnessed trigger"),)),
    Scenario("knight did not see the trap fire", "knight", 70),
)


if __name__ == "__main__":
    print(json.dumps([choose(scenario) for scenario in CASES], indent=2))
