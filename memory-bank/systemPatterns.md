# System Patterns & Architecture

## 1. Directory Structure Pattern
The repository organizes content by **Score Milestone Bands**, then by **Skill Area**:

```
d:/toeic/
├── .agents/              # AG Kit tooling, agents, skills, workflows
├── memory-bank/          # Project memory, context, roadmap, and patterns
├── 350-550/              # Current Foundation Band
│   ├── listening/        # Part 1, 2, 3, 4 theory, vocabulary, phonetics
│   └── reading/          # Part 5, 6, 7 grammar, vocabulary, reading strategies
├── 550-650/              # (Future) Intermediate Band
└── 650-800/              # (Future) Advanced & Mastery Band
```

---

## 2. Content Structuring Pattern
Each note inside a skill directory should follow a standard anatomy to ensure consistency:
- **Metadata / Header**: Topic, Target Part (e.g., Part 5), Score Band, Status (Draft / Verified / Synced).
- **Core Concept / Rule**: Plain explanation with linguistic rationale (why the rule works).
- **TOEIC Archetypes & Traps**: Common distractor patterns seen in actual tests (e.g., word family confusion, tense traps, homophones).
- **Verified Examples**: Contextual bilingual examples with clear analysis.
- **Vocabulary & Collocations**: High-frequency TOEIC collocations related to the topic.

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

