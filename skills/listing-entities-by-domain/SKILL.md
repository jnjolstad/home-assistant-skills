---
name: listing-entities-by-domain
description: Use when you need to find which Home Assistant entities exist for a domain such as light, sensor, or lock before reading or acting on them. Covers a read-only listing and how to filter results.
---

# Listing entities by domain

List entity IDs that belong to one domain (the part before the dot). This is
read-only and does not change any device.

## Steps

1. Pick one domain, e.g. `light`, `switch`, `sensor`, `lock`.
2. Retrieve the entity list and keep only entries whose `entity_id` starts with
   `<domain>.`. Do not trust a substring match such as `light` matching `sunlight.x`.
3. Return the matching IDs with their friendly names when present, sorted.
4. If the list is empty, say the domain has no entities rather than inventing one.

## Rules

- Listing is not permission to act. Any follow-up call that changes a device
  must go through the `calling-services` skill and the `hagate` gate.
- Keep results scoped to what the user asked for; do not dump every entity.
