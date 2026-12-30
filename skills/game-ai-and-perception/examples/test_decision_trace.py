from dataclasses import replace
import unittest

from decision_trace import CASES, Fact, Scenario, choose


class DecisionTraceTests(unittest.TestCase):
    def test_five_scenario_decisions(self):
        expected = ("guard", "collect-and-leave", "seek-cover", "inspect-hazard", "advance")
        for scenario, action in zip(CASES, expected, strict=True):
            with self.subTest(scenario=scenario.name):
                result = choose(scenario)
                self.assertEqual(result["selected"]["action"], action)
                self.assertTrue(result["selected"]["reason"])
                self.assertTrue(result["selected"]["tell"])
                self.assertTrue(result["selected"]["counter"])

    def test_damage_direction_cannot_reveal_source(self):
        result = choose(CASES[2])
        self.assertEqual(result["selected"]["subject"], "left lane")
        self.assertEqual([fact["kind"] for fact in result["known_facts"]], ["damage-direction"])
        self.assertNotIn("strike", [choice["action"] for choice in result["candidates"]])

    def test_known_target_still_requires_validation(self):
        seen = Fact("enemy", "practice target", 10, "sight")
        scenario = Scenario("blocked target", "driver", 60, observations=(seen,),
                            current=("strike", seen.subject))
        result = choose(scenario)
        self.assertEqual(result["selected"]["action"], "advance")
        self.assertIn("no longer eligible", result["selection_reason"])
        self.assertEqual(result["rejected"][0]["subject"], seen.subject)

        accepted = replace(scenario, allowed_targets=frozenset({seen.subject}))
        self.assertEqual(choose(accepted)["selected"]["action"], "strike")

    def test_party_facts_are_supplied_only_when_communicated(self):
        observer, teammate = CASES[3:]
        self.assertEqual(choose(teammate)["known_facts"], [])
        self.assertEqual(choose(teammate)["selected"]["action"], "advance")

        report = replace(observer.observations[0], source="scout report")
        reported = choose(replace(teammate, reports=(report,)))
        self.assertEqual(reported["selected"]["action"], "inspect-hazard")
        self.assertEqual(reported["known_facts"][0]["source"], "scout report")

    def test_expired_or_future_facts_do_not_affect_choice(self):
        scenario = CASES[3]
        for tick in (8, 15):
            with self.subTest(tick=tick):
                result = choose(replace(scenario, tick=tick))
                self.assertEqual(result["known_facts"], [])
                self.assertEqual(result["selected"]["action"], "advance")

    def test_switch_margin_keeps_an_eligible_current_goal(self):
        scenario = CASES[2]
        visible = Fact("enemy", "practice target", scenario.tick, "sight")
        scenario = replace(scenario, hp=25, observations=(visible,), current=("withdraw", "exit route"),
                           allowed_targets=frozenset({visible.subject}))
        result = choose(scenario)
        self.assertEqual(result["candidates"][0]["action"], "strike")
        self.assertEqual(result["selected"]["action"], "withdraw")

    def test_switch_margin_preserves_active_target_on_tie(self):
        visible = tuple(Fact("enemy", subject, 10, "sight") for subject in ("Amber", "Violet"))
        scenario = Scenario("stable target", "driver", 60, observations=visible,
                            allowed_targets=frozenset({"Amber", "Violet"}), current=("strike", "Violet"))
        self.assertEqual(choose(scenario)["selected"]["subject"], "Violet")
        first = replace(scenario, current=None, observations=tuple(reversed(visible)))
        self.assertEqual(choose(first)["selected"]["subject"], "Amber")


if __name__ == "__main__":
    unittest.main()
