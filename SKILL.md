---
name: obsidian-vault-linking
description: >
  Wires up the links inside an Obsidian vault so Graph View and backlinks actually
  work, and locks the convention into the project so every future file is created
  already linked. Full cycle: recon → root `_Index.md` (a project map) → wiki-links
  `[[...]]` across all notes → a "Related documents" section wherever real
  dependencies exist → a rule in the project's `CLAUDE.md` → a rule in the
  assistant's persistent memory → an integrity check via a bundled script. Use this
  skill whenever the user asks to "set up links", "link the files", "Obsidian links",
  "wiki-links", "make the Graph View work", "project map", "vault index", "table of
  contents for a folder", "backlinks", "connect the notes", or points at a vault
  folder and wants the connections to show up in Obsidian. Works in any Obsidian
  vault — the folder is passed as a parameter or inferred from context. Также
  срабатывает на русском: «установи связи», «выстрой связи между файлами», «связи
  в Obsidian», «wiki-ссылки», «сделай Graph View», «карта проектов», «индекс vault»,
  «оглавление папки», «backlinks», «свяжи описания». Works in the user's language;
  bilingual references (EN/RU) are bundled.
---

# Obsidian vault linking

This skill wires up the connections between files in an Obsidian vault so that Graph
View and backlinks come alive, and it cements the convention in the project so all
future files are created already linked. It's the full cycle: recon → root index →
wiki-links in notes → `CLAUDE.md` rule → persistent-memory rule → integrity check.

> **Bilingual.** The example references exist in both languages: `references/en/`
> (English) and `references/ru/` (Russian). A full Russian version of these
> instructions lives in `SKILL.ru.md`. Work in whatever language the user uses.

## Why this matters

Obsidian visualizes a graph of connections and shows backlinks (who links to this
file) — but only when mentions of one file inside another are written as **wiki-links**
`[[File name]]`. If files are mentioned as plain text or inside backticks, Obsidian
doesn't see the relationship, the graph stays empty, and the user is back to grepping
for mentions by hand.

This work isn't a one-off edit — it's introducing a **convention** into the project.
So the skill not only adds links, it locks the rule in: in the project's `CLAUDE.md`
(loaded every session) and in the assistant's persistent memory (loaded even more
reliably). That way all future files are created with the right links, unprompted.

## When to apply

- The user explicitly asks to set up/build links, a table of contents, a graph, backlinks.
- The user says "I opened this folder as an Obsidian vault, I want to see the connections."
- The user complains the Graph View is empty or that dependencies between notes are
  impossible to find by hand.
- A new project is gaining subfolder notes — offer to set links up proactively.

## When NOT to apply

- The project has no Obsidian usage and the user doesn't treat it as a vault (it's just
  a plain folder).
- There are too few files (one or two) — links are pointless.
- The user explicitly said "don't touch CLAUDE.md" or "don't write to memory" — then run
  only steps 2–4 (index + links + Related-documents section), skipping steps 5–6.

---

## Algorithm

### 1. Recon

Understand what you're working with first. Don't start editing until you've answered:

- **Where is the vault root?** By default it's the project folder the user mentioned.
  If they didn't, ask once and remember it.
- **What subfolders and files exist?** `ls -la <root>/` and `ls` per subfolder. Fix the
  structure in your head.
- **Is there an overview-file convention?** Often one note per subfolder. Conventions
  vary across vaults — `README.md`, `_note.md`, `index.md`, `<folder> overview.md`, or a
  localized name. **Detect the vault's actual convention and follow it; don't impose a
  new one.**
- **Is there already an `_Index.md` or another root index?** If so, read it in full.
  Don't overwrite — you'll extend it (see step 2).
- **Is there a `CLAUDE.md` at the root?** If not, you'll create one; if yes, you'll add a
  section, not rewrite the file.
- **Which dependencies between subfolders actually exist?** This is the important part.
  Read the existing notes carefully and find: shared entities (one bot, one channel, a
  shared data store, a common client), explicit references from one subfolder to another
  ("I apply the pattern from ..."), a pattern/solutions library and who uses it.
- **Does the assistant have persistent memory?** Check whether a memory index file
  (e.g. `MEMORY.md`) exists in the memory directory (its path is given in the session's
  system prompt). If yes, you'll add a feedback entry; if not, skip step 6 silently.

If anything is ambiguous (two competing overview-name conventions, or it's unclear
whether this is a vault or a plain folder), ask ONE precise question before editing.
Don't spread clarifications across several turns.

### 2. Root `_Index.md`

At the vault root, create (or extend an existing) `_Index.md` — a project map. This is
the single exception to the general rule "no overview files in the root," because it's
not an overview of the root folder, it's a navigation map.

**Structure** (adapt to the project's content; don't impose a template):

```markdown
# Project map — <vault name>

Root index of the workspace. Opens in Obsidian as the starting point — from here one
click reaches any project's overview or the reusable-solutions library.

> Kept current silently: when a subfolder is created, renamed, or deleted, this index
> is updated too.

## Overview documents
- [[<skills map, if any>]]
- [[CLAUDE]] — rules for working in this folder

## <Group 1 — e.g. "Bots" or "Projects">
| Project | Summary | Overview |
|---|---|---|
| <Name> | <stack/purpose> | [[<Name> — overview]] |

## Pattern library (if any)
[[Reusable solutions — overview]] — a catalog of reusable patterns.

## Obsidian settings for this folder
To make wiki-links to `.json` / `.xlsx` / other non-`.md` files clickable:
`Settings → Files & Links → Detect all file extensions = ON`
```

Decide grouping ("Bots", "Content pipeline", "Utilities") by meaning, not by template.
If all subfolders are homogeneous, keep one table without subsections. If there's a
pattern library, give it its own section.

**If `_Index.md` already exists** — open and read it. Preserve all the user's custom
sections. Add only the missing links. Don't reorder or rename if the user has their own
structure.

See `references/en/example_index.md` for a full worked example.

### 3. Wiki-links in the notes

Go through each overview note (`<folder> overview` or whatever the project uses as a
subfolder description) and convert mentions of project files into wiki-links.

**Syntax:**

- Markdown files: `[[File name without .md]]` — e.g. `[[System prompt]]`.
- JSON, XLSX, PDF and other non-`.md`: `[[File name with extension]]` — e.g.
  `[[project.config.json]]`. For these to be clickable, the Obsidian setting
  `Detect all file extensions = ON` is required (noted in `_Index.md`).
- Display alias: `[[Project overview|Project]]` — when you want a short label in the text.

**Where to apply:**

- In "What's in this folder" / "Folder structure" tables (`` `File.json` `` → `[[File.json]]`).
- In architecture diagrams and import checklists where artifact names are mentioned.
- In the "Related documents / Related scenarios" section (see step 4).
- In the decision history, when another file or subfolder is mentioned.

**What NOT to turn into wiki-links:**

- Names of modules / functions / classes of external systems (`telegram:SendMessage`,
  `pandas.DataFrame`).
- Identifiers (scenario ids, connection ids, UUIDs).
- Expressions / formulas (`{{1.message.chat.id}}`, `ifempty(...)`).
- Connection names and external service names (`@bot_username`, `gpt-4`, `OpenAI`).
- Any code literals — these aren't project files.

**Editing tactic:** make surgical `Edit`s, don't rewrite the whole file. Overview notes
often contain a long decision history that must be preserved byte-for-byte. One link =
one replacement.

### 4. "Related documents / Related scenarios" section

If a note genuinely depends on another note or a reusable pattern, add a dedicated
section to it. The goal: make Backlinks and Graph View show the connections explicitly,
not buried in prose.

**Template:**

```markdown
## Related documents
- [[<Pattern 1>]] — short note on how it's applied (in which branch/module).

## Related scenarios
- [[<Project A> — overview]] — nature of the link (shared bot, shared store, shared channel).
```

**Principles:**

- **Don't invent links.** Add the section only where the dependency is real and confirmed
  by the note's content. If the architecture explicitly says "I apply pattern X" — that's
  a link, add it. Merely similar context — don't invent.
- **Bidirectionality.** If A references B as a "related scenario," B's note should get a
  reciprocal section or at least a mention. That yields a clean Graph View.
- **A short explanation is mandatory.** A bare list of links with no explanation is
  useless. One or two lines on the nature of the link.

### 5. The rule in the project's `CLAUDE.md`

The goal is to cement the convention so all future files are created correctly linked.

**If `CLAUDE.md` already exists** at the vault root — add a new section (fit the numbering
to the file's existing structure). Don't rewrite existing sections.

**If there's no `CLAUDE.md`** — create a minimal file with a header "Project instructions —
<name>" and just this one section. The user will add other rules later.

**Section content** — see `references/en/example_claude_md_section.md`. Structure:

- Root `_Index.md` — what it is, when to update it (new subfolder, rename, new pattern).
- Wiki-link syntax (`.md` without extension, `.json`/other with extension, aliases).
- What not to turn into links.
- The mandatory "Related documents" section.
- Triggers for updating links: a new dependency on a pattern, a new pattern in the
  library, a shared entity between scenarios, a renamed artifact.

### 6. The rule in persistent memory

If the assistant has persistent memory (check the system prompt for the memory path and
whether a `MEMORY.md` index exists there), add a feedback memory about this rule. Then it
loads in all future sessions even if the user forgot to open the project via `CLAUDE.md`.

**What to create:**

1. A new file `feedback_<short_project>_obsidian_links.md` in the memory directory.
2. A row added to `MEMORY.md` (the memory index).

Format — see `references/en/example_memory_feedback.md`. Required elements: frontmatter
with `name`, `description`, `type: feedback`; a `## Why` section; a `## How to apply`
section; a pointer to the source of truth — the section in the project's `CLAUDE.md`.

**Tactic:** Read the existing `MEMORY.md` first, then Write the new feedback file, then a
surgical Edit to `MEMORY.md` to add one row.

### 7. Check

Run the script `scripts/check_wiki_links.py <vault root>` — it finds every wiki-link in
all `.md` files, verifies the targets exist, and counts incoming links per note. Use its
output as the report to the user.

```bash
python3 scripts/check_wiki_links.py <vault root> --orphans
# --hub-prefix "Overview "   only count notes with this prefix as graph hubs
# --json                     machine-readable report
```

**What it reports:**

- Working vs broken links.
- Broken links with the source file and target.
- Hub notes by incoming links — the central nodes of the graph.
- Orphan notes (with `--orphans`) — notes with no incoming and no outgoing links;
  candidates to connect or archive.

**Reliability:** the script strips fenced code blocks and inline code before scanning, so
`[[Example]]` shown inside a documentation snippet is **not** reported as broken. Any
remaining broken link is a real miss (typo, deleted file, rename) — fix it with an Edit
in the source file.

---

## Final report to the user

After the run, give a short, no-fluff report:

- How many notes were updated.
- How many wiki-links were added (working ones).
- Top 3 notes by incoming links — the central nodes of the graph.
- The one manual step the user must do in Obsidian: enable
  `Settings → Files & Links → Detect all file extensions = ON`.
- Where the `_Index.md` was created.

Don't describe every per-file change — the user will see the graph themselves. What
matters is what was done and where, at the project level.

---

## Working style

- **Work in the user's language.** Business-like tone, no emoji, no fluff.
- **Quietly, without excessive confirmations.** This is routine convention work. One
  clarifying question up front (if needed), then get to work.
- **Don't break what exists.** Overview notes often hold a long decision history. Make
  surgical Edits, don't rewrite.
- **Don't invent links.** Only what's genuinely confirmed by the notes' content.
- **The root `_Index.md` is the only exception** to the "no overview files in the root"
  rule. State this explicitly in the `CLAUDE.md` rule.
