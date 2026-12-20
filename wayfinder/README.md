# Wayfinder tracker (local markdown)

This repo tracks its wayfinding map as local markdown, not on an issue tracker.

- **Map**: `map.md` (label `wayfinder:map`).
- **Tickets**: `tickets/NNN-slug.md`, one per child issue of the map. The `NNN` id is the ticket's identity.
- **Frontmatter fields** on each ticket:
  - `type`: `research` | `prototype` | `grilling` | `task` (the `wayfinder:<type>` label)
  - `status`: `open` | `closed`
  - `assignee`: empty = unclaimed; a name = claimed
  - `blocked_by`: list of ticket ids. The ticket is unblocked when every listed ticket is `closed`.
- **Frontier**: tickets that are `open`, unblocked, and unassigned. Find them with `grep -l "status: open" tickets/*.md`, then check `blocked_by` and `assignee`.
- **Resolution**: append a `## Resolution` section to the ticket, set `status: closed`, and add a line under the map's **Decisions so far**.
- **Assets** (research findings, prototypes) are linked from the ticket, never pasted into it.
