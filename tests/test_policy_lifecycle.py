"""Synthetic lifecycle controls, including stale and malformed source events."""
from dataclasses import replace
from unittest import TestCase

from portfolio_projects.policy_lifecycle import PolicyRegistry, SourceEvent

T0 = "2026-11-29T12:00:00Z"
T1 = "2026-11-29T12:01:00Z"
T2 = "2026-11-29T12:02:00Z"


def event(version=1, **changes):
    fields = dict(event_id=f"event-{version}", source_id="baggage-policy", version=version,
        operation="publish", effective_at=T0, received_at=T0, account_scope="demo-a",
        text=f"Checked baggage fee is ${25 if version == 1 else 40}.",
        claims={"baggage_fee": 25 if version == 1 else 40})
    fields.update(changes)
    return SourceEvent(**fields)


class PolicyLifecycleTests(TestCase):
    def setUp(self):
        self.registry = PolicyRegistry()
        self.v1 = event()
        self.registry.apply(self.v1)

    def active(self, at=T0, scope="demo-a"):
        return self.registry.active(as_of=at, account_scope=scope)

    def test_revision_replaces_old_source_without_duplicate_active_chunks(self):
        self.registry.apply(event(2, effective_at=T1, received_at=T1))
        self.assertEqual([e.version for e in self.active(T1)], [2])
        self.assertEqual(self.registry.assess("baggage-policy", 1, as_of=T1,
                         account_scope="demo-a")["reason"], "superseded_version")

    def test_identical_replay_is_idempotent(self):
        before = self.registry.snapshot_id(as_of=T0, account_scope="demo-a")
        self.assertEqual(self.registry.apply(self.v1)["status"], "duplicate")
        self.assertEqual(before, self.registry.snapshot_id(as_of=T0, account_scope="demo-a"))

    def test_event_id_cannot_be_reused_for_different_content(self):
        with self.assertRaises(ValueError):
            self.registry.apply(replace(self.v1, text="Changed text"))
        self.assertEqual(self.active()[0].text, self.v1.text)

    def test_late_old_version_cannot_roll_back_revision(self):
        self.registry.apply(event(2, effective_at=T1, received_at=T1))
        outcome = self.registry.apply(event(1, event_id="late-old", received_at=T2))
        self.assertEqual(outcome["reason"], "non_increasing_version")
        self.assertEqual(self.active(T2)[0].version, 2)

    def test_future_effective_revision_waits_until_effective_time(self):
        self.registry.apply(event(2, effective_at=T2, received_at=T1))
        self.assertEqual(self.active(T1)[0].version, 1)
        self.assertEqual(self.active(T2)[0].version, 2)

    def test_backdated_policy_is_unavailable_before_receipt(self):
        self.registry.apply(event(2, effective_at=T1, received_at=T2))
        self.assertEqual(self.active(T1)[0].version, 1)
        self.assertEqual(self.active(T2)[0].version, 2)

    def test_withdrawal_never_revives_old_version(self):
        self.registry.apply(event(2, operation="withdraw", text="", claims={},
                                  effective_at=T1, received_at=T1))
        self.assertEqual(self.active(T1), [])
        self.assertEqual(self.registry.assess("baggage-policy", 1, as_of=T1,
                         account_scope="demo-a")["reason"], "withdrawn_source")

    def test_unapproved_revision_and_expiry_fail_closed(self):
        self.registry.apply(event(2, approved=False, effective_at=T1, received_at=T1))
        self.assertEqual(self.active(T1), [])
        other = PolicyRegistry()
        other.apply(event(valid_until=T1))
        self.assertEqual(other.active(as_of=T1, account_scope="demo-a"), [])

    def test_account_scope_is_checked_before_version_disclosure(self):
        self.assertEqual(self.active(scope="demo-b"), [])
        observation = self.registry.assess("baggage-policy", 1, as_of=T0, account_scope="demo-b")
        self.assertEqual(observation, {"eligible": False, "reason": "unavailable_source",
                                       "current_version": None})

    def test_scope_and_clock_regressions_are_rejected_without_mutation(self):
        self.registry.apply(event(2, effective_at=T1, received_at=T1))
        for changes in [dict(account_scope="demo-b"), dict(effective_at=T0), dict(received_at=T0)]:
            fields = dict(effective_at=T2, received_at=T2)
            fields.update(changes)
            self.assertEqual(self.registry.apply(event(3, **fields))["status"], "rejected")
        self.assertEqual(self.active(T2)[0].version, 2)

    def test_claim_mutation_cannot_change_an_accepted_event(self):
        self.v1.claims["baggage_fee"] = 999
        exported = self.active()[0]
        self.assertEqual(exported.claims["baggage_fee"], 25)
        exported.claims["baggage_fee"] = 888
        self.assertEqual(self.active()[0].claims["baggage_fee"], 25)

    def test_invalid_fields_fail_before_admission(self):
        for changes in [dict(version=True), dict(effective_at="2026-11-29"),
                        dict(approved="yes"), dict(text=""), dict(claims={"fee": float("nan")}),
                        dict(operation="withdraw", text="still present"), dict(valid_until=T0)]:
            with self.subTest(changes=changes), self.assertRaises((ValueError, TypeError)):
                event(**changes)
