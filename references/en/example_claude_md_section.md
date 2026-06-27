# Example section for CLAUDE.md

This section is added to the `CLAUDE.md` at the vault root. If the file does not
exist, create it with a minimal header and just this one section, numbered `## 1.`.
If the file already exists, find a logical place for it (after the folder overviews,
before the technical editing rules) and adjust the numbering accordingly.

---

## Section content

```markdown
## N. Links between files (Obsidian wiki-links)

The user opens the `<vault name>/` folder as a vault in Obsidian. For that reason all
markdown files must be linked to one another via **wiki-links** `[[File name]]`,
rather than referenced as plain text or in a backtick string. This gives you
clickable navigation, Graph View, and backlinks in Obsidian.

### Root index `_Index.md`

At the root of `<vault name>/` lives `_Index.md` — a map of all projects <and
reusable solutions, if any>. It is updated silently:

1. A new subfolder with an overview is created → add a row with `[[<folder> — overview]]`
   to the appropriate table.
2. A subfolder/overview is renamed → the link in `_Index.md` is synced.
3. A new pattern is added to `<reusable-solutions library>/` (if such a section exists) →
   add a row to the "Pattern library" section with `[[<file name without .md>]]`.

`_Index.md` is the only exception to the "no folder overviews at the root" rule. It is
not an overview of the root itself, but a navigation map of the projects inside it.

### Wiki-links in overview and documentation files

When creating or editing any `.md` in `<vault name>/`, every reference to another
project file is written as a wiki-link:

- Markdown files: `[[File name without .md]]` — for example, `[[System prompt]]`.
- JSON/XLSX/PDF and other non-`.md` files: `[[File name with extension]]` — for example,
  `[[<Project>.config.json]]`. For Obsidian to make such links clickable, its
  settings must have `Files & Links → Detect all file extensions = ON`.
- Display alias: `[[<Project> — overview|Project]]` — when you want a short name to
  appear in the text.

This applies:

- In the "What's in this folder" table (instead of `` `File.json` `` — `[[File.json]]`).
- In architecture diagrams and checklists (wherever artifact names are mentioned).
- In the "Related documents / Related scenarios" section (see below).

Do not turn into wiki-links: module and function names of external systems, ids,
formulas, connection names, external service names — these are not project files.

### The "Related documents / Related scenarios" section

If an overview references other subfolders of `<vault name>/` or reusable patterns,
the overview file must include a dedicated section of the form:

\`\`\`markdown
## Related documents

- [[<Pattern>]] — a brief note on which module/branch it is applied in.
- [[<Other project> — overview]] — a note on the nature of the relationship.
\`\`\`

The goal is for these links to be explicit in Obsidian's Graph View and Backlinks,
rather than buried in the prose of the development history.

### When to update links

Silently, on any change in meaning:

1. A project starts using a new pattern → add a wiki-link to that pattern in
   "Related documents".
2. A new pattern appears in the library → its file is created and the link is written
   into `_Index.md` and `<library> — overview.md`.
3. A project starts depending on another project (shared resource, shared entity) →
   add a wiki-link in "Related scenarios" in both overviews.
4. An artifact file is renamed → simultaneously update the link to it in all overviews
   and in `_Index.md`.
```

## Principles

- **Section numbering** — adjust it to the existing CLAUDE.md. If the file already has
  sections 1, 2, 3, the new section becomes 4 or the nearest free number.
- **Vault name** — substitute the real folder name (for example, "Knowledge Base",
  "Workspace", "Docs").
- **Adapt to the content** — if the project has no pattern library, remove the mentions
  of the library. If `_Index.md` has no "Summary documents" section, remove the
  corresponding note.
