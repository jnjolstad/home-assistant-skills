# home-assistant-skills

Skill pack for Home Assistant agents, plus `hagate.py`, a stdlib-only safety
gate that classifies service calls as `read` or `write`.

## Layout

- `skills/reading-entity-state/SKILL.md`
- `skills/listing-entities-by-domain/SKILL.md`
- `skills/calling-services/SKILL.md`
- `hagate.py`: `classify(domain, service)` and `gate(domain, service, approved)`
- `test_hagate.py`, `test_skills.py`: unit tests

## Safety model

- Default-deny: any service not on `READ_ALLOWLIST` is `write`, including unknown
  and malformed input.
- `gate` permits reads always; writes only when `approved is True`, otherwise it
  raises `GateRefused`.
- **The write allowlist is the only thing standing between an agent and physical
  devices.** Locks, alarms, garage doors and covers are writes. Adding to the
  read allowlist is a human decision and should be reviewed as a safety change.

## Limits

- The project does not contact any Home Assistant instance.
- It does not read tokens or configuration files.
- The gate is a library check; an agent that bypasses `hagate` can still call
  Home Assistant directly. Enforce the gate in whatever code actually sends calls.

## Tests

    python3 -m unittest -v
