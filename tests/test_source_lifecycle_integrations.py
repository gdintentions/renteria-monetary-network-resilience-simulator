from dataclasses import replace
import importlib.util
from pathlib import Path
import sys
from unittest import TestCase

from portfolio_projects.policy_lifecycle import PolicyRegistry, SourceEvent
from evidenceweave.pipeline import EvidenceWeave

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


sg = load("sourcegate_lifecycle_test", "portfolio_projects/renteria-sourcegate/sourcegate.py")
tl = load("tracelens_lifecycle_test", "portfolio_projects/renteria-tracelens/tracelens.py")
jev = load("jev_policy_test", "portfolio_projects/jev-routed-genai-support-desk/policy_gate.py")
T0 = "2026-11-29T12:00:00Z"
T1 = "2026-11-29T12:01:00Z"


def policy(version=1, **changes):
    fields = dict(event_id=f"e{version}", source_id="baggage-policy", version=version,
        operation="publish", effective_at=T0, received_at=T0, account_scope="demo-a",
        text=f"The checked baggage fee is ${25 if version == 1 else 40}.",
        claims={"baggage_fee": 25 if version == 1 else 40})
    fields.update(changes)
    return SourceEvent(**fields)


class LifecycleIntegrationTests(TestCase):
    def setUp(self):
        self.registry = PolicyRegistry()
        self.v1 = policy()
        self.registry.apply(self.v1)

    def admission(self, doc, at=T0):
        return sg.run("What is the baggage fee?", ["baggage_fee"], lambda q: [doc],
            lambda q, ds: {d.id: "relevant" for d in ds}, lambda q: [],
            allowed_hosts={"policy.example"}, source_registry=self.registry,
            as_of=at, account_scope="demo-a")

    def evidence(self, event):
        return sg.Evidence(event.document_key, event.text, "https://policy.example/baggage",
            "2099-01-01", event.claims, source_id=event.source_id, source_version=event.version)

    def trace(self):
        return {"retrieval_ran": True, "top_k": 1, "min_score": 0.0,
                "candidates": [{"id": "passage-v1", "score": 1.0}],
                "kept_ids": ["passage-v1"], "used_ids": ["passage-v1"],
                "source_versions": {"passage-v1": {"source_id": "baggage-policy", "version": 1}}}

    def preview(self):
        return jev.prepare_preview(self.registry, "baggage-policy", session_account="demo-a",
            requested_account="demo-a", as_of=T0)["preview"]

    def test_sourcegate_rejects_old_version_even_with_future_expiry(self):
        self.assertEqual(self.admission(self.evidence(self.v1))["status"], "CITED_EXTRACTS")
        self.registry.apply(policy(2, effective_at=T1, received_at=T1))
        outcome = self.admission(self.evidence(self.v1), T1)
        self.assertEqual(outcome["status"], "NEEDS_REVIEW")
        self.assertEqual(outcome["lifecycle"]["checks"][0]["reason"], "superseded_version")

    def test_sourcegate_checks_missing_metadata_and_content_binding(self):
        old = sg.Evidence("no-version", self.v1.text, "https://policy.example/baggage",
                          "2099-01-01", self.v1.claims)
        self.assertEqual(self.admission(old)["lifecycle"]["checks"][0]["reason"], "missing_source_version")
        altered = replace(self.evidence(self.v1), text="The checked baggage fee is $999.")
        self.assertEqual(self.admission(altered)["lifecycle"]["checks"][0]["reason"], "unbound_evidence")

    def test_tracelens_identifies_stale_usage_and_keeps_text_out(self):
        self.assertEqual(tl.diagnose_lifecycle(self.trace(), self.registry, as_of=T0,
            account_scope="demo-a")["status"], "CURRENT_SELECTED_SOURCES")
        self.registry.apply(policy(2, effective_at=T1, received_at=T1))
        result = tl.diagnose_lifecycle(self.trace(), self.registry, as_of=T1, account_scope="demo-a")
        self.assertEqual(result["status"], "INELIGIBLE_SOURCE_USED")
        self.assertNotIn(self.v1.text, str(result))

    def test_tracelens_rejects_missing_or_extra_source_metadata(self):
        for changes in [{"source_versions": {}}, {"source_versions": {"passage-v1": {
            "source_id": "baggage-policy", "version": 1, "text": "unexpected"}}}]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                tl.diagnose_lifecycle({**self.trace(), **changes}, self.registry,
                                     as_of=T0, account_scope="demo-a")

    def test_evidenceweave_does_not_compare_superseded_versions_as_live_conflicts(self):
        self.registry.apply(policy(2, effective_at=T1, received_at=T1))
        engine = EvidenceWeave.from_policy_registry(self.registry, as_of=T1,
            account_scope="demo-a", subject="checked baggage")
        result = engine.query("checked baggage fee")
        self.assertFalse(result.conflicts)
        self.assertEqual([c.value for c in result.claims], ["40"])
        self.assertTrue(all(s.version == 2 for s in engine.sources.values()))

    def test_tracelens_does_not_invent_usage_for_unobserved_answers(self):
        trace = {**self.trace(), "used_ids": None}
        self.assertEqual(tl.diagnose_lifecycle(trace, self.registry, as_of=T0,
            account_scope="demo-a")["status"], "ANSWER_USAGE_UNOBSERVED")

    def test_evidenceweave_retains_conflicts_between_distinct_current_sources(self):
        self.registry.apply(policy(source_id="other-policy", event_id="other-event",
            text="The checked baggage fee is $35.", claims={"baggage_fee": 35}))
        engine = EvidenceWeave.from_policy_registry(self.registry, as_of=T0,
            account_scope="demo-a", subject="checked baggage")
        self.assertTrue(engine.query("checked baggage fee").conflicts)

    def test_jev_revalidates_a_held_preview_after_update_and_withdrawal(self):
        preview = self.preview()
        self.registry.apply(policy(2, effective_at=T1, received_at=T1))
        outcome = jev.approve_preview(self.registry, preview, reviewer_role="reviewer",
                                     reviewer_account="demo-a", as_of=T1)
        self.assertEqual(outcome["reason"], "superseded_version")
        self.registry.apply(policy(3, operation="withdraw", text="", claims={},
                                   effective_at=T1, received_at=T1))
        outcome = jev.approve_preview(self.registry, preview, reviewer_role="reviewer",
                                     reviewer_account="demo-a", as_of=T1)
        self.assertEqual(outcome["reason"], "withdrawn_source")
        self.assertFalse(outcome["delivered"])

    def test_jev_permission_boundary_and_tampered_preview(self):
        self.assertIsNone(jev.prepare_preview(self.registry, "baggage-policy", session_account="demo-b",
            requested_account="demo-a", as_of=T0)["preview"])
        for preview, role, account, reason in [
            (self.preview(), "requester", "demo-a", "permission_denied"),
            (self.preview(), "reviewer", "demo-b", "permission_denied"),
            (replace(self.preview(), text="Unsupported promise"), "reviewer", "demo-a", "preview_content_mismatch")]:
            self.assertEqual(jev.approve_preview(self.registry, preview, reviewer_role=role,
                reviewer_account=account, as_of=T0)["reason"], reason)
        valid = jev.approve_preview(self.registry, self.preview(), reviewer_role="reviewer",
                                   reviewer_account="demo-a", as_of=T0)
        self.assertEqual(valid["status"], "APPROVAL_SIMULATED")
        self.assertFalse(valid["action_executed"])

    def test_jev_expiry_and_approval_clock_revalidation(self):
        registry = PolicyRegistry()
        registry.apply(policy(valid_until=T1))
        preview = jev.prepare_preview(registry, "baggage-policy", session_account="demo-a",
            requested_account="demo-a", as_of=T0)["preview"]
        expired = jev.approve_preview(registry, preview, reviewer_role="reviewer",
            reviewer_account="demo-a", as_of=T1)
        self.assertEqual(expired["reason"], "expired_source")
        reversed_clock = jev.approve_preview(registry, preview, reviewer_role="reviewer",
            reviewer_account="demo-a", as_of="2026-11-29T11:59:59Z")
        self.assertEqual(reversed_clock["reason"], "approval_before_preview")
