# ⚒️ StudyForge

> **Forge Knowledge. Master Skills.** 🐉

**StudyForge** is a planned cross-platform Python command-line tool for organizing learning concepts, attaching source references, and creating hands-on practice exercises with traceable, verifiable requirements. Generated learning artifacts are portable Markdown files.

> 🚧 **Project status:** Planning, targeting v0.1.0. The example commands below describe the proposed CLI, **not yet implemented**.

## 🗺️ The mission

Turn knowledge into practice: **reference → concept → exercise → implementation → verification**.

- 🏰 Create learning categories and concepts.
- 📖 Attach references, including individual book chapters and sections.
- ⚔️ Create exercises with source citations.
- 🎯 Organize requirements into several independent groups.
- ✅ Track implementation and verification separately.
- 🌿 Store ordinary Markdown files inside or outside existing Git repositories.

## 🛡️ Artifact names

These RPG-themed names do **not** change the agreed feature scope.

| StudyForge term | Original term |
| --- | --- |
| 🏰 **Discipline** | Learning category |
| ✨ **Skill** | Concept |
| 📖 **Tome** | Reference |
| ⚔️ **Quest** | Practice exercise / project |
| 🎯 **Objective** | Requirement |
| 🏆 **Achievement** | Completed exercise |
| 🌟 **Mastery** | Learning progress |

## 💻 Proposed CLI

```console
studyforge discipline create "Electronics"
studyforge skill create "Arduino Programming" --discipline "Electronics"
studyforge tome add "Arduino Cookbook" --skill "Arduino Programming" --type book
studyforge tome chapter add --book "Arduino Cookbook" --chapter 3 --title "Digital Input and Output"
studyforge quest create "LED Controller" --skill "Arduino Programming"
studyforge objective group add --quest "LED Controller" --name "Initialization"
studyforge objective add --quest "LED Controller" --group "Initialization" --text "Configure an output pin"
```

CLI spelling and options are illustrative until implementation.

## 📜 Example generated Quest

````markdown
# ⚔️ Quest: LED Controller

## Skill
Arduino Programming

## 📖 References
- Tome: Arduino Cookbook
- Chapter: 3, Digital Input and Output

## 🎯 Objectives

### Group 1: Initialization

| Requirement ID | Requirement | Implemented | Verified |
| --- | --- | --- | --- |
| REQ-001 | Configure an output pin | [ ] | [ ] |
| REQ-002 | Set the initial LED state | [ ] | [ ] |

### Group 2: LED Control

| Requirement ID | Requirement | Implemented | Verified |
| --- | --- | --- | --- |
| REQ-003 | Turn the LED on | [x] | [ ] |
| REQ-004 | Turn the LED off | [ ] | [ ] |

## 🔨 Implementation Notes

## 🔍 Verification Evidence

## 🏆 Lessons Learned
````

The table stores literal Markdown check states (`[ ]` and `[x]`); their display may vary by viewer. Implementation and verification are independent.

## 🗂️ Proposed workspace

```text
my-learning-repo/
├── electronics/
│   └── arduino-programming/
│       ├── README.md
│       ├── tomes/
│       │   └── arduino-cookbook/
│       │       ├── README.md
│       │       └── chapter-03.md
│       └── quests/
│           └── led-controller.md
└── programming/
    └── python/
        ├── README.md
        ├── tomes/
        └── quests/
```

## 🌍 Platforms and design constraints

- 🐍 **Language:** Python; command: `studyforge`.
- 💻 **Target systems:** Unix/Linux, macOS, Windows 32-bit/64-bit, subject to supported runtimes and platform testing.
- 📂 **Output directory:** user-selectable, defaulting to the current working directory.
- 📝 **Output:** Markdown, with the filesystem as the source of truth.
- 🔓 **No required service:** local artifact generation does not require a database, account, or network connection.
- 🌿 **Git-friendly:** writing within an existing repository is supported by design; no Git configuration changes or automatic commits in the first iteration.

## 🏗️ Development roadmap

The full **v0.1.0 implementation plan and Requirements Verification Traceability Matrix** are maintained separately:

### [📜 View the StudyForge Roadmap & RVTM Lite](ROADMAP.md)

The linked document tracks **22 requirements over five milestones**, with requirement IDs, requirement text, proposed implementation files, proposed test files, and individual **Implemented** and **Tested** checkboxes. All status boxes are initially unchecked.

🔮 Native Git commands, automated commits, history views, and extra RPG mechanics are prospective later enhancements, **not original v0.1.0 requirements**.

## 🤝 Principles of the forge

1. **Stay portable:** learning artifacts belong to the user.
2. **Stay traceable:** exercises link back to their sources.
3. **Stay verifiable:** implementation is not the same as testing.
4. **Stay simple:** RPG terminology adds character, not scope.

---

*📖 Gather the knowledge. ⚔️ Practice the skill. 🔨 Forge your mastery.*