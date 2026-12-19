# ⚒️ StudyForge v0.1.0 · Implementation Roadmap & RVTM Lite

> **Forge Knowledge. Master Skills.** 🐉

**Status:** Planning. All implementation and tested boxes start unchecked; paths below are **proposed ownership targets**, not evidence that files already exist.

## 🧭 How to use this matrix

- **ID:** Stable traceability identifier for a v0.1.0 requirement.
- **Requirement:** The expected observable behavior.
- **Implemented by:** Proposed source file(s) responsible for the behavior.
- **Test file:** Proposed automated test(s).
- **Implemented / Tested:** Mark independently with `[x]` only after the work or test passes.
- If a requirement changes, keep its ID and update the wording deliberately; do not silently reuse an ID.

## 📜 Requirements verification traceability matrix

| ID | Requirement text | Implemented by | Test file | Implemented | Tested |
| --- | --- | --- | --- | :---: | :---: |
| **Milestone 1 · Foundation** | | | | | |
| SF-001 | Provide an installable Python package exposing the `studyforge` command. | `pyproject.toml`; `src/client/cli.py` | `tests/test_cli.py` | [ ] | [ ] |
| SF-002 | Parse grouped CLI commands and provide helpful usage/errors for invalid input. | `src/client/cli.py` | `tests/test_cli.py` | [ ] | [ ] |
| SF-003 | Accept a user-selected output directory and default to the current working directory. | `src/studyforge/workspace.py` | `tests/test_workspace.py` | [ ] | [ ] |
| SF-004 | Build filesystem paths and normalize artifact names safely on Unix, macOS, and Windows. | `src/studyforge/paths.py` | `tests/test_paths.py` | [ ] | [ ] |
| SF-005 | Create/update Markdown without silently overwriting existing user content. | `src/studyforge/storage.py` | `tests/test_storage.py` | [ ] | [ ] |
| **Milestone 2 · Disciplines and Skills** | | | | | |
| SF-006 | Create a Discipline (learning category) with a Markdown entry. | `src/studyforge/disciplines.py` | `tests/test_disciplines.py` | [ ] | [ ] |
| SF-007 | Create a Skill (concept) under a Discipline with a Markdown overview and description. | `src/studyforge/skills.py` | `tests/test_skills.py` | [ ] | [ ] |
| SF-008 | List existing Disciplines and Skills from the workspace. | `src/studyforge/disciplines.py`; `src/studyforge/skills.py` | `tests/test_listing.py` | [ ] | [ ] |
| **Milestone 3 · Tomes and Source Traceability** | | | | | |
| SF-009 | Attach one or more Tome references (books, websites, documentation, papers or videos) to a Skill. | `src/studyforge/tomes.py` | `tests/test_tomes.py` | [ ] | [ ] |
| SF-010 | Record separately addressable book chapters and sections for a Tome. | `src/studyforge/tomes.py` | `tests/test_tome_sections.py` | [ ] | [ ] |
| SF-011 | Write reference titles, types, locations and chapter/section details to Markdown. | `src/studyforge/templates.py`; `src/studyforge/tomes.py` | `tests/test_tome_markdown.py` | [ ] | [ ] |
| **Milestone 4 · Quests and Objectives** | | | | | |
| SF-012 | Create a Quest (practice exercise/project) under a Skill as a Markdown file. | `src/studyforge/quests.py` | `tests/test_quests.py` | [ ] | [ ] |
| SF-013 | Include a References section in each Quest linking back to its Tome and relevant chapter/section. | `src/studyforge/quests.py`; `src/studyforge/templates.py` | `tests/test_quest_references.py` | [ ] | [ ] |
| SF-014 | Support multiple named Objective groups within one Quest. | `src/studyforge/objectives.py` | `tests/test_objective_groups.py` | [ ] | [ ] |
| SF-015 | Render one four-column Markdown table per Objective group: Requirement ID, Requirement, Implemented, Verified. | `src/studyforge/templates.py` | `tests/test_objective_tables.py` | [ ] | [ ] |
| SF-016 | Allocate unique, stable requirement IDs within a Quest. | `src/studyforge/objectives.py` | `tests/test_objective_ids.py` | [ ] | [ ] |
| SF-017 | Add and preserve Objective requirement text in the requested group. | `src/studyforge/objectives.py` | `tests/test_objectives.py` | [ ] | [ ] |
| SF-018 | Maintain independent Markdown status values `[ ]`/`[x]` for implementation and verification. | `src/studyforge/objectives.py` | `tests/test_objective_status.py` | [ ] | [ ] |
| SF-019 | Include space for implementation notes, verification evidence and lessons learned in each Quest. | `src/studyforge/templates.py` | `tests/test_quest_template.py` | [ ] | [ ] |
| **Milestone 5 · Portability and Acceptance** | | | | | |
| SF-020 | Keep generated learning artifacts in Markdown, with no required database, account or network connection. | `src/studyforge/storage.py`; `src/studyforge/templates.py` | `tests/test_offline_markdown.py` | [ ] | [ ] |
| SF-021 | Allow output into an existing Git repository without changing Git settings or automating commits. | `src/studyforge/workspace.py` | `tests/test_git_compatibility.py` | [ ] | [ ] |
| SF-022 | Verify supported behavior on Unix/Linux, macOS and Windows (32/64-bit where supported by the chosen Python runtime). | `.github/workflows/platform-tests.yml` (proposed); packaging docs | `tests/test_platform_smoke.py`; platform CI runs | [ ] | [ ] |

### Milestone 1 Sub allocations:

| ID | Requirement text | Allocation|  Implemented by | Test file | Implemented | Tested |
| --- | --- | --- | --- | --- | :---: | :---: |
| SF-005A |  The client shall support the option to create a new Discipline  | SF-005| `src/client/cli.py` | `test/client/cli.py` | [] | [] |
| SF-005A1 |  The client shall support the option to create file structure for all other deliverables when creating a new Discipline | SF-005A | `src/client/cli.py` | `test/client/cli.py` | [] | [] |
| SF-005A |  The client shall support the option to create a new Skill | SF-005| `src/client/cli.py` | `test/client/cli.py` | [] | [] |
| SF-005A |  The client shall support the option to create a new Quest | SF-005| `src/client/cli.py` | `test/client/cli.py` | [] | [] |

## 🏁 Milestone exit criteria

1. **Foundation:** `studyforge` can be invoked, paths are valid and file changes are safe.
2. **Disciplines & Skills:** a learner can organize and list concepts in Markdown.
3. **Tomes:** source records, chapters and sections can be attached and referenced.
4. **Quests:** exercises can be generated with grouped four-column requirement tables and independent statuses.
5. **Acceptance:** Markdown remains usable in an ordinary directory or an existing Git repository; supported platforms have test evidence.

**v0.1.0 complete when:** every requirement above is implemented and tested, and platform acceptance evidence is recorded.

## 🔮 Deferred, not v0.1.0 requirements

- Native Git initialization, staging, committing, tagging and history viewing.
- Extra RPG mechanics: experience points, leveling, automated achievements or gamification systems.
- A database, server or cloud sync service.

## 📝 Verification log (fill in as work progresses)

| Date | Requirement ID(s) | Test command / environment | Result | Evidence / commit |
| --- | --- | --- | --- | --- |
| | | | | |

## ⚔️ Scope guardrail

**Discipline = category, Skill = concept, Tome = reference, Quest = exercise, Objective = requirement.** These naming changes preserve the original requirements; they do not add functionality.
