"""Simplified sample of KinoTown's AI review step.

A separate AI model looks at every shot and returns a list of problems as JSON.
A second pass looks only at the opening seconds, where most viewers decide to stay.
This module cleans up both answers, merges them, and decides whether the video
needs another round of fixes. It has no dependencies and calls no AI itself.
"""
from dataclasses import dataclass

KINDS = {"glitch", "contact", "body", "overlap", "text", "other"}
TOLERANCE = 0.6  # seconds: two reports this close together are the same problem


@dataclass(frozen=True)
class Finding:
    start: float
    end: float
    kind: str
    what: str
    notice: int  # 3 = most viewers see it, 2 = attentive viewers, 1 = only when paused


def parse(answer: dict) -> list[Finding]:
    """Turn a model's JSON into findings. Malformed entries are skipped, not fatal."""
    found = []
    for item in answer.get("found") or []:
        try:
            start = float(item["from"])
            found.append(Finding(
                start=start,
                end=float(item.get("to") or start),
                kind=item.get("kind") if item.get("kind") in KINDS else "other",
                what=str(item.get("what") or "")[:300],
                notice=min(3, max(1, int(item.get("notice") or 1))),
            ))
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
    return sorted(found, key=lambda f: -f.notice)


def same_problem(a: Finding, b: Finding) -> bool:
    return a.kind == b.kind and a.start < b.end + TOLERANCE and b.start < a.end + TOLERANCE


def merge(full: list[Finding], opening: list[Finding]) -> list[Finding]:
    """Combine both passes. If both saw the same problem, the stricter rating wins."""
    merged = [max([f, *(o for o in opening if same_problem(f, o))], key=lambda x: x.notice)
              for f in full]
    merged += [o for o in opening if not any(same_problem(o, f) for f in full)]
    return sorted(merged, key=lambda f: -f.notice)


def needs_work(found: list[Finding]) -> bool:
    """One problem most viewers see, or two that attentive viewers see."""
    return any(f.notice >= 3 for f in found) or sum(f.notice >= 2 for f in found) >= 2
