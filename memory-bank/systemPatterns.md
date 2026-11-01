# System Patterns & Architecture

## 1. Directory Structure Pattern
The repository organizes content by **Score Milestone Bands**, then by **Skill Area**:

```
d:/toeic/
├── .agents/              # AG Kit tooling, agents, skills, workflows
├── memory-bank/          # Project memory, context, roadmap, and patterns
├── Study4/               # Study4 self-study track
│   └── Vocabulary/       # toeic_vocab_list01.csv, vocabulary_import_template.csv
├── Zim/                  # Zim foundation materials
│   └── Vocabulary/       # Listening 01–06, Reading 01–04, template
├── 350-550/              # Foundation Band course notes (Part 5 Master Course, etc.)
├── 550-650/              # (Future) Intermediate Band
└── 650-800/              # (Future) Advanced & Mastery Band
```

---

## 2. Content Structuring Pattern (7-Section Anatomy A–G)
Each chapter in the TOEIC Master series strictly follows the 7-Section Anatomy:
- **Header / Metadata**: Chapter number, topic name, tier (1–4), difficulty level, prerequisites.
- **Section A. Core Theory**: Plain explanation focused on TOEIC test mechanics and business context (no academic fluff).
- **Section B. Recognition Rules (Signal Words & Structural Rules)**: Rapid identification patterns, formula matrices, trigger keywords.
- **Section C. Examples (TOEIC-Style)**: Contextual examples with sentence analysis, formulas, and Vietnamese translations.
- **Section D. Trap Analysis (5 bẫy điển hình mức 800+)**: Detailed breakdown of distractor tricks and root-cause explanations.
- **Section E. Practice (30 câu — 3 Levels)**: 10 Level 1 (Basic), 10 Level 2 (Intermediate), 10 Level 3 (Advanced 800+), accompanied by 100% full answer keys, translations, and explanations.
- **Section F. Mini Test (20 câu)**: Timed 12-minute test simulating real examination conditions with answer matrix, translations, and explanations.
- **Section G. Review Sheet**: Single-page high-density summary table and 3-step rapid decision checklist.

---

## 3. Notion Integration Pattern & Page Map
- Local files act as the **Single Source of Truth (SSOT)**.
- Integration layer: Notion MCP Server (`easy-notion-mcp`) configured in `.agents/mcp_config.json`.
- **Active Notion Page Hierarchy**:
  - **Root Workspace Page**: `Toeic` (`3d9f38a5-696d-8030-a199-e377ce9a3b53`)
    - 🎧 **Listening**: `3d9f38a5-696d-812b-aa92-c76f0a6699ba`
    - 📖 **Reading**: `3d9f38a5-696d-813b-8e4b-d7b2d9881b53`
      - 📚 **TOEIC Part 5 Master Course**: `3d9f38a5-696d-81fc-80f4-d860207b680d`
        - 📝 **Ch01 — Word Forms**: `3d9f38a5-696d-8104-af79-fcb08424884f`
        - 🔤 **Ch05 — Pronouns**: `3d9f38a5-696d-8134-9028-dfa133e39299`
        - ⏳ **Ch02 — Tenses**: `3d9f38a5-696d-81a0-ba73-f31abcb5699f`
        - 🤝 **Ch04 — Subject–Verb Agreement**: `3d9f38a5-696d-81ff-a4a3-e995637746c1`
        - 🔄 **Ch03 — Active & Passive Voice**: `3d9f38a5-696d-813a-95dd-f6fab3831df5`
        - 📍 **Ch06 — Prepositions**: `3d9f38a5-696d-810c-b796-f73b1f42b88d`
        - 🔗 **Ch07 — Conjunctions & Transitions**: `3d9f38a5-696d-8103-b39f-c792c44ba34f`
        - 🎯 **Ch08 — Gerunds & Infinitives**: `3d9f38a5-696d-81cf-89ce-c1cb786692b9`
        - ✨ **Ch09 — Participles & Participle Clauses**: `3d9f38a5-696d-8102-8074-ff4146437281`
        - 🔍 **Ch10 — Relative Clauses**: `3d9f38a5-696d-8143-ae2b-f67e936abcc9`
        - 📖 **Ch11 — Contextual Vocabulary**: `3d9f38a5-696d-817d-9282-f30e455d4f5b`
        - 🧩 **Ch12 — Collocations & Fixed Expressions**: `3d9f38a5-696d-8140-9742-dfa6f0bdba48`
- Mapping strategy:
  - Local notes under `350-550/reading/part5/` sync to parent page `TOEIC Part 5 Master Course`.

---

## 4. Vocabulary Dataset Pipeline Pattern (`toeic-vocab-builder`)
- **Dataset Storage**:
  - `Study4/Vocabulary/`: Dedicated to Study4 self-study lists (`toeic_vocab_list01.csv`, etc.).
  - `Zim/Vocabulary/`: Dedicated to Zim course lessons (`Listening - Lesson XX`, `Reading - Lesson XX`).
- **Invariants**:
  - Schema: `word,phonetic,translation_vi,explanation,example,example_vi,type,group_name`.
  - Group Name Convention: Supports both Zim (`<Listening|Reading> - Lesson XX`) and Study4 (`List XX` / `Study4 - List XX`).
  - RFC 4180 Escaping: Fields containing commas or quotes must be enclosed in `""`.
  - Embedded Synonyms: `"{definition} (Syn: syn1, syn2)"`.
  - Quality Gate: Verified via automated script `.agents/skills/toeic-vocab-builder/scripts/validate_vocab.py`.

