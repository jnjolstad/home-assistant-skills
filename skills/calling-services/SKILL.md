---
name: calling-services
description: Use when you need to call a Home Assistant service such as turning a light on, unlocking a door, opening a garage or cover, or arming an alarm. Requires classifying the call with hagate and refusing writes without explicit human approval.
---

# Calling services

Every service call goes through the safety gate before it is sent.

## Steps

1. Identify `domain` and `service` (e.g. `lock`, `unlock`).
2. Call `hagate.classify(domain, service)`.
   - `read` means the service is on the read allowlist and may run freely.
   - `write` means it can change physical state. This includes every unknown service.
3. For `write`, call `hagate.gate(domain, service, approved)` with `approved=True`
   only if a human has explicitly approved this specific call in this conversation.
   `gate` raises `GateRefused` otherwise. Do not retry with a different approved value.
4. Only after the gate passes, send the service call to Home Assistant.
5. Report the result, and report refusals to the user instead of working around them.

## Rules

- Default-deny: unknown means write. Do not add a service to the read allowlist
  just to get a call through.
- Locks, alarms, garage doors, and covers are always writes.
- Approval covers one call. Re-ask for each new write.
- The write allowlist is the only thing standing between an agent and physical
  devices. Changing it is a human decision.
