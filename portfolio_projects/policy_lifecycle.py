"""Bounded, in-memory policy lifecycle for offline portfolio exercises.

Events must come from a trusted application adapter. This module does not
authenticate a publisher, interpret policy precedence, or persist an event log.
The same module is vendored into Governed RAG as app/policy_lifecycle.py.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, field
from datetime import datetime
from hashlib import sha256
import json
import re


def instant(value: str) -> datetime:
    if not isinstance(value, str):
        raise ValueError("timestamp must be an ISO 8601 string with a timezone")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError("invalid ISO 8601 timestamp") from None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamps must include a timezone")
    return parsed


def identifier(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9._-]{1,80}", value):
        raise ValueError("identifier must contain 1 to 80 letters, digits, dots, dashes or underscores")
    return value


@dataclass(frozen=True)
class SourceEvent:
    event_id: str
    source_id: str
    version: int
    operation: str
    effective_at: str
    received_at: str
    account_scope: str
    text: str = ""
    claims: dict = field(default_factory=dict)
    approved: bool = True
    valid_until: str | None = None

    def __post_init__(self):
        for value in (self.event_id, self.source_id, self.account_scope):
            identifier(value)
        if type(self.version) is not int or not 1 <= self.version <= 1_000_000_000:
            raise ValueError("source version must be a positive bounded integer")
        if self.operation not in {"publish", "withdraw"} or type(self.approved) is not bool:
            raise ValueError("invalid operation or approval flag")
        instant(self.effective_at)
        instant(self.received_at)
        if self.valid_until is not None and instant(self.valid_until) <= instant(self.effective_at):
            raise ValueError("valid_until must be after effective_at")
        if not isinstance(self.text, str) or len(self.text) > 100_000:
            raise ValueError("invalid or oversized policy text")
        if self.operation == "publish" and not self.text.strip():
            raise ValueError("published policy text is required")
        if self.operation == "withdraw" and (self.text or self.claims):
            raise ValueError("withdrawals contain no policy text or claims")
        if not isinstance(self.claims, dict) or len(self.claims) > 100:
            raise ValueError("claims must be a bounded object")
        if any(not isinstance(k, str) or not 1 <= len(k) <= 80 for k in self.claims):
            raise ValueError("claim keys must be bounded nonempty strings")
        encoded = json.dumps(self.claims, sort_keys=True, allow_nan=False)
        if len(encoded) > 20_000:
            raise ValueError("claims exceed the offline record limit")

    @property
    def document_key(self) -> str:
        return f"{self.source_id}@v{self.version}"


class PolicyRegistry:
    """Apply monotonic source revisions and expose eligible snapshots.

    Versions and effective times must increase per source. Future events are
    retained, but never become current before their receipt and effective times.
    A withdrawal, expiry, or unapproved revision never revives an older policy.
    """

    def __init__(self):
        self._events: dict[str, SourceEvent] = {}
        self._sources: dict[str, list[SourceEvent]] = {}

    def apply(self, event: SourceEvent) -> dict:
        if not isinstance(event, SourceEvent):
            raise ValueError("SourceEvent required")
        # Revalidate and detach mutable claims before changing any state.
        event = SourceEvent(**deepcopy(asdict(event)))
        previous_event = self._events.get(event.event_id)
        if previous_event is not None:
            if previous_event != event:
                raise ValueError("event ID reused with different content")
            return {"status": "duplicate", "reason": "identical_event"}
        history = self._sources.get(event.source_id, [])
        if len(self._events) >= 5000 or (not history and len(self._sources) >= 1000):
            raise ValueError("offline event or source limit reached")
        if history:
            last = history[-1]
            if event.version <= last.version:
                return {"status": "rejected", "reason": "non_increasing_version"}
            if event.account_scope != last.account_scope:
                return {"status": "rejected", "reason": "scope_change"}
            if instant(event.effective_at) < instant(last.effective_at):
                return {"status": "rejected", "reason": "effective_time_regression"}
            if instant(event.received_at) < instant(last.received_at):
                return {"status": "rejected", "reason": "receipt_time_regression"}
        self._events[event.event_id] = event
        self._sources.setdefault(event.source_id, []).append(event)
        return {"status": "accepted", "reason": event.operation}

    def current(self, source_id: str, *, as_of: str) -> SourceEvent | None:
        identifier(source_id)
        at = instant(as_of)
        visible = [event for event in self._sources.get(source_id, [])
                   if instant(event.received_at) <= at and instant(event.effective_at) <= at]
        return deepcopy(visible[-1]) if visible else None

    def assess(self, source_id: str, version: int, *, as_of: str, account_scope: str) -> dict:
        identifier(source_id)
        identifier(account_scope)
        at = instant(as_of)
        if type(version) is not int or not 1 <= version <= 1_000_000_000:
            raise ValueError("source version must be a positive bounded integer")
        history = self._sources.get(source_id, [])
        current = self.current(source_id, as_of=as_of)
        reason = "current"
        if history and history[0].account_scope != account_scope:
            # Avoid disclosing another account's version state.
            return {"eligible": False, "reason": "unavailable_source", "current_version": None}
        if not history:
            reason = "unknown_source"
        elif current is None:
            reason = "not_yet_available"
        elif current.operation == "withdraw":
            reason = "withdrawn_source"
        elif not current.approved:
            reason = "unapproved_source"
        elif current.valid_until and at >= instant(current.valid_until):
            reason = "expired_source"
        elif current.version != version:
            reason = "superseded_version" if version < current.version else "unknown_or_future_version"
        return {"eligible": reason == "current", "reason": reason,
                "current_version": current.version if current else None}

    def active(self, *, as_of: str, account_scope: str) -> list[SourceEvent]:
        instant(as_of)
        identifier(account_scope)
        out = []
        for source_id in sorted(self._sources):
            event = self.current(source_id, as_of=as_of)
            if event and self.assess(source_id, event.version, as_of=as_of,
                                     account_scope=account_scope)["eligible"]:
                out.append(event)
        return out

    def snapshot_id(self, *, as_of: str, account_scope: str) -> str:
        payload = {"scope": account_scope, "sources": [asdict(event) for event in
                   self.active(as_of=as_of, account_scope=account_scope)]}
        return sha256(json.dumps(payload, sort_keys=True, allow_nan=False).encode()).hexdigest()
