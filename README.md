# obsidian-vault-linking — a Claude skill

A [Claude](https://claude.com/claude-code) skill that **wires up the links inside an
Obsidian vault** so Graph View and backlinks actually work — and then locks the
convention into the project so every future note is created already linked.

It's not a one-off cleanup. It runs the full cycle and leaves the rule behind:

> recon → root `_Index.md` (a project map) → `[[wiki-links]]` across the notes →
> a **Related documents** section wherever real dependencies exist →
> a rule in the project's `CLAUDE.md` → a rule in the assistant's persistent memory →
> an integrity check via a bundled script.

> 🌍 **Bilingual.** The skill is English-first (`SKILL.md`); a full Russian mirror lives
> in `SKILL.ru.md`, and every example reference exists in `references/en/` and
> `references/ru/`. The skill works in whatever language the user uses.

---

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The skill — the 7-step algorithm (English) |
| `SKILL.ru.md` | Full Russian mirror of the algorithm |
| `references/en/`, `references/ru/` | Worked examples: a root `_Index.md`, the `CLAUDE.md` section, the memory-feedback entry |
| `scripts/check_wiki_links.py` | Link-integrity checker (broken links, hub notes, orphans) |
| `obsidian-vault-linking.skill` | The packaged bundle (zip) for one-shot import |

## The link checker

`scripts/check_wiki_links.py` is a dependency-free Python script (3.9+) that audits a
vault's graph health:

```bash
python3 scripts/check_wiki_links.py /path/to/vault --orphans
# --hub-prefix "Note "   only count notes with this prefix as graph hubs
# --json                 machine-readable report
```

It reports working vs **broken** links (with source and target), the busiest **hub
notes** by incoming links, and **orphan notes** (no incoming and no outgoing links).
Crucially, it **strips fenced code blocks and inline code before scanning**, so a
`[[Example]]` shown inside documentation is never reported as a false-positive broken
link — every reported break is a real miss.

## How to use it

### With Claude Code (as a skill)

Copy the `obsidian-vault-linking/` folder into your skills directory (e.g.
`~/.claude/skills/`). Claude auto-discovers it via `SKILL.md`. Then ask it to "set up
the links in this vault" (or in Russian, «установи связи»), pointing at a folder.

### As a standalone tool

You don't need Claude — `SKILL.md` reads as a clear playbook for organizing an Obsidian
vault, and `check_wiki_links.py` runs on its own against any vault.

## Conventions, not magic

The skill follows a few opinionated but adaptable conventions: one overview note per
subfolder, a root `_Index.md` as the project map, and an explicit *Related documents*
section for real dependencies. It **detects and follows your vault's existing
convention** rather than imposing its own, and it never invents links that aren't
backed by the notes' content.

## License

[MIT](LICENSE) © Anton Akimov

---

# obsidian-vault-linking — скилл для Claude

Скилл для [Claude](https://claude.com/claude-code), который **выстраивает связи внутри
Obsidian vault**, чтобы заработали Graph View и backlinks, и закрепляет соглашение в
проекте — чтобы каждая будущая заметка создавалась уже связанной.

Это не разовая уборка. Скилл проходит полный цикл и оставляет правило:

> разведка → корневой `_Index.md` (карта проектов) → `[[wiki-ссылки]]` в заметках →
> раздел **«Связанные документы»** там, где есть реальные зависимости →
> правило в `CLAUDE.md` проекта → правило в постоянной памяти ассистента →
> проверка скриптом.

> 🌍 **Двуязычно.** Скилл English-first (`SKILL.md`); полная русская версия —
> `SKILL.ru.md`, а каждый пример-референс есть в `references/en/` и `references/ru/`.
> Скилл работает на языке пользователя.

## Что внутри

- `SKILL.md` — скилл, алгоритм из 7 шагов (английский).
- `SKILL.ru.md` — полная русская версия алгоритма.
- `references/en/`, `references/ru/` — примеры: корневой `_Index.md`, раздел для
  `CLAUDE.md`, feedback-запись в память.
- `scripts/check_wiki_links.py` — проверка целостности ссылок (битые, узлы-хабы, сироты).
- `obsidian-vault-linking.skill` — собранный пакет (zip) для разового импорта.

## Проверка ссылок

```bash
python3 scripts/check_wiki_links.py /путь/к/vault --orphans
# --hub-prefix "Описание "   считать узлами графа только заметки с этим префиксом
# --json                     машиночитаемый отчёт
```

Скрипт (Python 3.9+, без зависимостей) показывает рабочие и **битые** ссылки,
заметки-**хабы** по входящим ссылкам и **сироты** (без входящих и исходящих связей).
Главное — он **вырезает code-блоки и inline-код перед сканированием**, поэтому
`[[Пример]]` внутри документации никогда не попадёт в «битые» ложно.

## Лицензия

[MIT](LICENSE) © Anton Akimov
