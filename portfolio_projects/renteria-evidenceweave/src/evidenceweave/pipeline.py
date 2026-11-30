from __future__ import annotations

import json
from collections import Counter

from .graph import ClaimGraph
from .models import Answer, Claim, EvidenceBlock, Modality, Source
from .scoring import cosine_text, evidence_integrity


class EvidenceWeave:
    def __init__(self) -> None:
        self.sources: dict[str, Source] = {}
        self.blocks: dict[str, EvidenceBlock] = {}
        self.graph = ClaimGraph()

    @classmethod
    def from_policy_registry(cls, registry, *, as_of, account_scope, subject):
        """Build a fresh graph from current source versions and authored claims.

        The caller supplies a shared subject/applicability context. This does not
        infer policy conditions, extract claims, or resolve source precedence.
        Rebuild after an update; this object is a snapshot, not a live subscription.
        """
        if not isinstance(subject, str) or not 1 <= len(subject.strip()) <= 200:
            raise ValueError("an explicit bounded claim subject is required")
        engine = cls()
        engine.lifecycle_snapshot = registry.snapshot_id(as_of=as_of, account_scope=account_scope)
        for event in registry.active(as_of=as_of, account_scope=account_scope):
            key = event.document_key
            engine.add_source(Source(key, f"{event.source_id} version {event.version}",
                                     version=event.version))
            block_id = f"{key}:policy"
            engine.add_block(EvidenceBlock(block_id, key, Modality.text, event.text))
            for predicate, value in event.claims.items():
                if value is None or (isinstance(value, str) and not value.strip()):
                    continue
                rendered = value if isinstance(value, str) else json.dumps(value, sort_keys=True)
                engine.add_claim(Claim(f"{key}:{predicate}", subject, predicate, rendered, [block_id]))
        return engine

    def add_source(self, source: Source) -> None:
        if source.source_id in self.sources or len(self.sources) >= 1000:
            raise ValueError("Duplicate source or source limit")
        self.sources[source.source_id] = source

    def add_block(self, block: EvidenceBlock) -> None:
        if block.block_id in self.blocks or len(self.blocks) >= 5000:
            raise ValueError("Duplicate evidence or block limit")
        if block.source_id not in self.sources:
            raise KeyError(f"unknown source: {block.source_id}")
        self.blocks[block.block_id] = block

    def add_claim(self, claim: Claim) -> None:
        if claim.claim_id in self.graph.claims or len(self.graph.claims) >= 10000:
            raise ValueError("Duplicate claim or claim limit")
        missing = [item for item in claim.evidence_ids if item not in self.blocks]
        if missing:
            raise KeyError(f"unknown evidence blocks: {missing}")
        self.graph.add(claim)

    def query(self, query: str, limit: int = 4) -> Answer:
        if (
            not isinstance(query, str)
            or not 1 <= len(query.strip()) <= 4000
            or type(limit) is not int
            or not 1 <= limit <= 20
        ):
            raise ValueError("Query/limit outside bounded contract")
        ranked = sorted(
            self.blocks.values(),
            key=lambda block: cosine_text(query, block.content),
            reverse=True,
        )[:limit]
        ranked_ids = {block.block_id for block in ranked}
        claims = [
            claim
            for claim in self.graph.claims.values()
            if ranked_ids.intersection(claim.evidence_ids)
        ]
        conflicts = self.graph.conflicts(claims)
        modalities = {block.modality for block in ranked}
        source_ids = {block.source_id for block in ranked}

        semantic = sum(cosine_text(query, block.content) for block in ranked) / max(len(ranked), 1)
        graph_support = min(1.0, sum(len(claim.evidence_ids) for claim in claims) / 4)
        cross_modal = min(1.0, len(modalities) / 3)
        reliability = sum(self.sources[s].authority for s in source_ids) / max(len(source_ids), 1)
        freshness = sum(self.sources[s].freshness for s in source_ids) / max(len(source_ids), 1)
        contradiction = min(1.0, len(conflicts) / max(len(claims), 1))
        ambiguity = 1.0 if not claims else max(0.0, 1 - min(1.0, len(claims) / 3))
        score = evidence_integrity(
            semantic=semantic,
            graph_support=graph_support,
            cross_modal=cross_modal,
            source_reliability=reliability,
            freshness=freshness,
            contradiction=contradiction,
            ambiguity=ambiguity,
        )

        summary = self._summarize(claims, conflicts)
        return Answer(query, summary, tuple(claims), tuple(ranked), score, tuple(conflicts))

    @staticmethod
    def _summarize(claims: list[Claim], conflicts: list[str]) -> str:
        if not claims:
            return "The indexed evidence does not support a defensible answer."
        grouped: Counter[tuple[str, str, str]] = Counter(
            (claim.subject, claim.predicate, claim.value) for claim in claims
        )
        statements = [
            f"{subject} {predicate} {value}"
            for (subject, predicate, value), _count in grouped.most_common(3)
        ]
        answer = "; ".join(statements) + "."
        if conflicts:
            answer += " Conflicting evidence was detected and should be reviewed."
        return answer

    def dashboard_metrics(self) -> dict[str, int]:
        return {
            "sources": len(self.sources),
            "evidence_blocks": len(self.blocks),
            "claims": len(self.graph.claims),
            "conflicts": len(self.graph.conflicts()),
            "modalities": len({block.modality for block in self.blocks.values()}),
        }


def modality_label(modality: Modality) -> str:
    return modality.value.title()
