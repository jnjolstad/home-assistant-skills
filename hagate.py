"""Safety gate for Home Assistant service calls.

Default-deny: any (domain, service) pair not on READ_ALLOWLIST is a write.
The write allowlist is the only thing standing between an agent and
physical devices (locks, garage doors, covers, alarms, ...). Anything not
explicitly read-only must be approved by a human before it is sent.

Stdlib only. This module never contacts Home Assistant and never reads
tokens or config files.
"""

from __future__ import annotations

# Services known to be read-only. Exact (domain, service) matches only.
# Keep this list short; adding an entry means "an agent may call this freely".
READ_ALLOWLIST: frozenset[tuple[str, str]] = frozenset({
    ("weather", "get_forecasts"),
    ("calendar", "get_events"),
    ("todo", "get_items"),
})


class GateRefused(PermissionError):
    """Raised when a write call is attempted without explicit approval."""


def classify(domain, service) -> str:
    """Return 'read' for allowlisted read-only services, otherwise 'write'.

    Unknown, malformed, or non-string inputs are classified as 'write'.
    """
    if not isinstance(domain, str) or not isinstance(service, str):
        return "write"
    if (domain, service) in READ_ALLOWLIST:
        return "read"
    return "write"


def gate(domain, service, approved) -> bool:
    """Permit a service call or raise GateRefused.

    Read calls are always permitted. Write calls require approved to be the
    boolean True; any other value (None, 1, "yes", ...) is refused.
    """
    if classify(domain, service) == "read":
        return True
    if approved is True:
        return True
    raise GateRefused(
        f"write service {domain}.{service} refused: not approved"
    )
