"""Reproduce synthetic source-version checks across four portfolio projects."""
from __future__ import annotations

import argparse
from dataclasses import replace
from datetime import datetime, timezone
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "portfolio_projects/renteria-evidenceweave/src"))
from portfolio_projects.policy_lifecycle import PolicyRegistry, SourceEvent
from evidenceweave.pipeline import EvidenceWeave


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def report(source_revision=None):
    sg = load("sourcegate_lifecycle_demo", "portfolio_projects/renteria-sourcegate/sourcegate.py")
    tl = load("tracelens_lifecycle_demo", "portfolio_projects/renteria-tracelens/tracelens.py")
    jev = load("jev_lifecycle_demo", "portfolio_projects/jev-routed-genai-support-desk/policy_gate.py")
    fixture = ROOT / "portfolio_projects/source_lifecycle_demo/events.json"
    events = [SourceEvent(**row) for row in json.loads(fixture.read_text())]
    first, revised, withdrawn = events
    registry = PolicyRegistry()
    checks = []

    def check(name, observed, expected):
        checks.append({"id": name, "expected": expected, "observed": observed,
                       "passed": observed == expected})

    def admitted(event, at):
        doc = sg.Evidence(event.document_key, event.text, "https://policy.example/baggage",
            "2099-01-01", event.claims, source_id=event.source_id, source_version=event.version)
        return sg.run("How much is the baggage fee?", ["baggage_fee"], lambda q: [doc],
            lambda q, ds: {d.id: "relevant" for d in ds}, lambda q: [],
            allowed_hosts={"policy.example"}, source_registry=registry,
            as_of=at, account_scope="demo-a")

    def weave(at):
        return EvidenceWeave.from_policy_registry(registry, as_of=at,
            account_scope="demo-a", subject="checked baggage")

    def approval(preview, at):
        return jev.approve_preview(registry, preview, reviewer_role="reviewer",
                                   reviewer_account="demo-a", as_of=at)

    registry.apply(first)
    check("sourcegate_current_v1", admitted(first, first.effective_at)["status"], "CITED_EXTRACTS")
    trace = {"retrieval_ran": True, "top_k": 1, "min_score": 0.0,
             "candidates": [{"id": "baggage-v1-passage", "score": 1.0}],
             "kept_ids": ["baggage-v1-passage"], "used_ids": ["baggage-v1-passage"],
             "source_versions": {"baggage-v1-passage": {"source_id": first.source_id, "version": 1}}}
    check("tracelens_current_binding", tl.diagnose_lifecycle(trace, registry,
        as_of=first.effective_at, account_scope="demo-a")["status"], "CURRENT_SELECTED_SOURCES")
    preview = jev.prepare_preview(registry, first.source_id, session_account="demo-a",
        requested_account="demo-a", as_of=first.effective_at)["preview"]
    check("jev_current_approval_simulation", approval(preview, first.effective_at)["status"], "APPROVAL_SIMULATED")
    registry.apply(revised)
    check("sourcegate_old_version_rejected", admitted(first, revised.effective_at)["lifecycle"]["checks"][0]["reason"], "superseded_version")
    check("sourcegate_current_v2", admitted(revised, revised.effective_at)["status"], "CITED_EXTRACTS")
    check("tracelens_stale_usage_observed", tl.diagnose_lifecycle(trace, registry,
        as_of=revised.effective_at, account_scope="demo-a")["status"], "INELIGIBLE_SOURCE_USED")
    current_graph = weave(revised.effective_at)
    check("evidenceweave_only_current_claim", [c.value for c in current_graph.query("checked baggage fee").claims], ["40"])
    check("evidenceweave_no_historical_version_conflict", list(current_graph.query("checked baggage fee").conflicts), [])
    check("jev_stale_preview_held", approval(preview, revised.effective_at)["reason"], "superseded_version")
    other = replace(revised, event_id="secondary-v1", source_id="secondary-policy", version=1,
                    text="The checked baggage fee is $35.", claims={"baggage_fee": 35})
    registry.apply(other)
    check("evidenceweave_current_conflict_retained", bool(weave(revised.effective_at).query("checked baggage fee").conflicts), True)
    registry.apply(replace(withdrawn, event_id="secondary-withdrawn", source_id="secondary-policy", version=2))
    registry.apply(withdrawn)
    check("sourcegate_withdrawn_policy_rejected", admitted(revised, withdrawn.effective_at)["lifecycle"]["checks"][0]["reason"], "withdrawn_source")
    check("evidenceweave_no_active_evidence", weave(withdrawn.effective_at).dashboard_metrics()["evidence_blocks"], 0)
    check("jev_withdrawn_preview_held", approval(preview, withdrawn.effective_at)["reason"], "withdrawn_source")
    check("jev_new_preview_unavailable", jev.prepare_preview(registry, first.source_id,
        session_account="demo-a", requested_account="demo-a", as_of=withdrawn.effective_at)["status"], "POLICY_HELD")
    check("duplicate_event_replay", registry.apply(withdrawn)["status"], "duplicate")
    check("late_old_event_rejected", registry.apply(replace(first, event_id="late-old-v1",
        received_at=withdrawn.received_at))["status"], "rejected")
    check("jev_other_account_denied", jev.prepare_preview(registry, first.source_id,
        session_account="demo-b", requested_account="demo-a", as_of=withdrawn.effective_at)["status"], "ACCESS_DENIED")
    inputs = ["portfolio_projects/policy_lifecycle.py", "portfolio_projects/source_lifecycle_demo/events.json",
        "portfolio_projects/renteria-sourcegate/sourcegate.py", "portfolio_projects/renteria-tracelens/tracelens.py",
        "portfolio_projects/renteria-evidenceweave/src/evidenceweave/pipeline.py",
        "portfolio_projects/renteria-evidenceweave/src/evidenceweave/models.py",
        "portfolio_projects/jev-routed-genai-support-desk/policy_gate.py", "scripts/source_lifecycle_demo.py"]
    return {"schema": 1, "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_revision": source_revision, "python": platform.python_version(),
        "scope": "Developer-authored fictional policies and deterministic adapters; no live model, authentication, delivery, or independent policy validation.",
        "model_calls": 0, "checks": checks,
        "summary": {"passed": sum(c["passed"] for c in checks), "total": len(checks)},
        "input_sha256": {path: sha256((ROOT / path).read_bytes()).hexdigest() for path in inputs}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path)
    parser.add_argument("--source-revision")
    args = parser.parse_args()
    result = report(args.source_revision)
    text = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(text)
    else:
        print(text, end="")
    if result["summary"]["passed"] != result["summary"]["total"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
