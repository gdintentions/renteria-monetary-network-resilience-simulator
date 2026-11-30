"""Offline JEV extension: revalidate a policy-bound preview at approval.

Trusted session/reviewer context is supplied by the test harness. This is not
authentication, customer delivery, a payment/refund action, or a live model.
"""
from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class PolicyPreview:
    account_scope: str
    source_id: str
    version: int
    text: str
    prepared_at: str


def prepare_preview(registry, source_id, *, session_account, requested_account, as_of):
    if session_account != requested_account:
        return {"status": "ACCESS_DENIED", "preview": None}
    current = registry.current(source_id, as_of=as_of)
    if current is None:
        return {"status": "POLICY_HELD", "reason": "unavailable_policy", "preview": None}
    assessment = registry.assess(source_id, current.version, as_of=as_of,
                                 account_scope=requested_account)
    if not assessment["eligible"]:
        return {"status": "POLICY_HELD", "reason": assessment["reason"], "preview": None}
    return {"status": "REVIEW_HELD", "preview": PolicyPreview(
        requested_account, source_id, current.version, current.text, as_of)}


def approve_preview(registry, preview, *, reviewer_role, reviewer_account, as_of):
    if (not isinstance(preview, PolicyPreview) or reviewer_role != "reviewer"
            or reviewer_account != preview.account_scope):
        return {"status": "APPROVAL_DENIED", "reason": "permission_denied",
                "delivered": False, "action_executed": False}
    # A clock regression cannot approve a draft before it was prepared.
    from portfolio_projects.policy_lifecycle import instant
    if instant(as_of) < instant(preview.prepared_at):
        return {"status": "APPROVAL_DENIED", "reason": "approval_before_preview",
                "delivered": False, "action_executed": False}
    assessment = registry.assess(preview.source_id, preview.version, as_of=as_of,
                                 account_scope=reviewer_account)
    if not assessment["eligible"]:
        return {"status": "APPROVAL_DENIED", "reason": assessment["reason"],
                "delivered": False, "action_executed": False}
    current = registry.current(preview.source_id, as_of=as_of)
    if current.text != preview.text:
        return {"status": "APPROVAL_DENIED", "reason": "preview_content_mismatch",
                "delivered": False, "action_executed": False}
    return {"status": "APPROVAL_SIMULATED", "source_id": preview.source_id,
            "source_version": preview.version,
            "text_sha256": sha256(preview.text.encode()).hexdigest(),
            "delivered": False, "action_executed": False}
