# Example feedback memory entry for auto-memory

The user's auto-memory is organized as a directory with a single `MEMORY.md` (the index) and
a set of individual `.md` files, one per entry. The `feedback` type means
"a rule/convention that the user has explicitly established."

> This step applies only if the assistant has a persistent file-based memory
> (auto-memory). If it doesn't, skip the step without comment.

## Entry file

Created in the memory directory under a name like `feedback_<short_project>_obsidian_links.md`.
Keep the name short, in Latin characters, with words separated by underscores — so it's easy to find with `grep`.

File structure:

```markdown
---
name: File links in <vault name> (Obsidian wiki-links)
description: Every file reference in .md files inside <vault name> is written as [[wiki-links]]; the root holds _Index.md as a project map; descriptions of related projects and patterns are explicitly linked to each other
type: feedback
---

The folder `<vault name>/` is opened by the user as a vault in Obsidian. So any
reference to one file from another must be written as an Obsidian **wiki-link**,
not as plain text or a string in backticks. This gives clickable navigation,
Graph View, and backlinks.

## Why

The user works in Obsidian and wants to see the connections between projects as a living graph,
rather than searching for references manually with grep. Without wiki-links the Graph View stays empty,
and the descriptions turn into isolated files.

## How to apply

### 1. Root `_Index.md` in `<vault name>/`

The root of `<vault name>/` holds `_Index.md` (an exception to the "no folder description in the root" rule —
this is a project map, not a description of the root). It contains wiki-links to:

- summary documents (if any);
- descriptions of all subfolders (`[[<folder> — overview]]`);
- patterns (if there is a library) (`[[<pattern name>]]`).

Updated silently whenever a subfolder or pattern is added/renamed/removed.

### 2. Wiki-links inside files

When creating or editing any `.md` in `<vault name>/`:

- Markdown files: `[[File name without .md]]`.
- JSON / other non-`.md` files: `[[File name with extension]]` (requires `Detect all file extensions = ON`).
- Alias: `[[<Project> — overview|<Project>]]`.

Apply this: in "What's in the folder" tables, in architecture diagrams and checklists when
referencing artifact names, and in the "Related documents / Related scenarios" section.

**Do not turn** into wiki-links: module names of external systems, ids, formulas, connection
names, names of external services.

### 3. "Related documents" section

If a description depends on other descriptions or patterns — a mandatory dedicated section
with explicit wiki-links and a short note on the nature of the connection.

### 4. When to update

Silently, no questions asked:

1. A project starts using a new pattern → wiki-link in "Related documents".
2. A new pattern appears in the library → the file is created, and the link is added to
   `_Index.md` and to the library's description.
3. A project starts depending on another project → wiki-links in "Related scenarios" in
   both descriptions.
4. An artifact file is renamed → the link is fixed in all descriptions and in `_Index.md`.

The source of truth for this rule in the repository is the "File links (Obsidian
wiki-links)" section in `<vault name>/CLAUDE.md`. When the rule changes, both
sources are synchronized.
```

## Entry in `MEMORY.md`

`MEMORY.md` is the memory index — one entry = one line, a link to a file. Append a
line to the end of the index:

```markdown
- [File links in <vault name> (Obsidian wiki-links)](feedback_<short_project>_obsidian_links.md) — every file reference in .md files is written as [[wiki-links]]; the root of <vault name> holds _Index.md as a project map; a "Related documents" section is mandatory whenever connections exist
```

## How to record into memory

1. First Read the existing `MEMORY.md` (it's in the same directory).
2. Write the new feedback file.
3. Edit `MEMORY.md` — add one line. Do NOT overwrite the whole file.
