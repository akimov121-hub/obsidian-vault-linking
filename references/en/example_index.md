# Example root `_Index.md`

A generic sample index for a working vault where projects live in subfolders,
each with its own overview file. Use it as a structural template — **do not copy it
verbatim**: the groups and text should match the contents of the specific vault.

```markdown
# Project map <vault name>

Root index of the working folder. Opens in Obsidian as the starting point — from here
a single click takes you to any project's overview or to the library of
reusable solutions.

> This file is kept current silently: whenever a subfolder is created, renamed, or
> deleted, this index is updated too. The same applies to links to new patterns.

---

## Overview documents

- [[Skill map]] — catalog of all projects and the stack in use.
- [[CLAUDE]] — rules for working in the folder.

---

## Projects

| Project | Stack / platform | Overview |
|---|---|---|
| Project A | <stack> | [[Project A — overview]] |
| Project B | <stack> | [[Project B — overview]] |
| Project C | <stack> | [[Project C — overview]] |

---

## Content pipeline (example of a semantic cluster)

Several projects working together as a unit. Grouped because they share a
resource (a common target channel / common sink / common editorial team).

| Project | Role in the unit | Overview |
|---|---|---|
| Generator | Intake → moderation → scheduled publishing | [[Generator — overview]] |
| Publisher | One-off on-demand publishing, cross-posting | [[Publisher — overview]] |

---

## Pattern library

[[Reusable solutions — overview]] — a reference of ready-made patterns. Check it before
building a new project.

Current patterns:

- [[Access control]] — whitelist by identifier + alert to the owner.
- [[Protection against empty inbound]] — filtering out updates that lack required fields.

---

## Obsidian settings for this folder

To make wiki-links to `.json` / `.xlsx` / other non-`.md` files clickable,
in Obsidian:

`Settings → Files & Links → Detect all file extensions = ON`
```

## Grouping principles

- **Uniform subfolders → one table.** If all folders are of the same kind (e.g., all
  "bots"), don't invent artificial subgroups.
- **Semantic clusters → separate sections.** If you have, say, "production" and
  "learning experiments" — these are different sections with a note on how they differ.
- **Pattern library / shared resources — always separate.** These aren't "one of the
  projects," they're infrastructure.
- **Overview documents (skill maps, shared references) — a separate first
  section.** They sit above individual projects in the hierarchy.
