---
name: reading-entity-state
description: Use when you need the current state or attributes of one Home Assistant entity (e.g. a sensor or light). Explains a read-only lookup, its inputs, and how to interpret the result.
---

# Reading entity state

Read the current state of a single entity. This is a read-only operation and
is classified as `read` by `hagate.classify`.

## Steps

1. Know the full `entity_id` (`domain.object_id`, e.g. `sensor.living_room_temp`).
   If you only have a name, use the `listing-entities-by-domain` skill first.
2. Request the state of that one entity. Do not fetch every state to find one.
3. Read `state` (a string, often `unknown` or `unavailable` when the device is
   offline) and `attributes` (a mapping, may be empty).
4. Report the value with its unit and `last_updated` if the user cares about freshness.

## Rules

- Never guess a state. If the entity is missing or `unavailable`, say so.
- Do not treat a state as a command result; reading state never changes a device.
- Credentials for the Home Assistant API are supplied by the user out of band.
  This project does not read tokens or config files.
