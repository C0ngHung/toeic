# Product Context

## 1. Why This Project Exists
TOEIC preparation materials are often scattered across books, online forums, and class handouts. Learners often face:
- Unverified or superficial grammar rules and test tips.
- Lack of a centralized, trustworthy knowledge base.
- Friction in reviewing materials while on mobile devices or during daily commute.

This project establishes a clean, local-first knowledge base where theory is researched, synthesized, and strictly verified before being pushed into Notion as a structured, mobile-accessible study hub.

---

## 2. Problems It Solves
- **Information Reliability**: Raw notes from class or internet sources are scrutinized and verified for linguistic correctness and TOEIC relevance.
- **Structured Knowledge Retrieval**: Knowledge is organized systematically by score bands and test parts rather than messy ad-hoc documents.
- **Portability & Spaced Repetition**: Pushing to Notion enables seamless cross-platform studying, filtering, and spaced repetition.

---

## 3. How It Works (Pipeline)
```
[Raw Theory / Curriculum Planning]
           │
           ▼
[Research & Deep Verification]
           │
           ▼
[Structured Local Markdown Docs (SSOT)] (7-Section Anatomy A–G)
           │
           ▼ (Git Feature Branch Commit)
[Version Controlled Repository] (`feat/part5-content`)
           │
           ▼ (via Notion MCP `easy-notion-mcp`)
[Notion Workspace / Live Mobile Study Pages]
```

---

## 4. User Experience & Achievements
- **Clean, Searchable Markdown Notes**: Maintained locally in Antigravity IDE / VS Code as the permanent Single Source of Truth.
- **Automated Sync to Notion**: Every chapter synced cleanly without formatting degradations (Unicode arrows, zero HTML tags).
- **Part 5 Master Course**: 12 chapters, 600 questions with comprehensive Vietnamese explanations live on Notion.
- **Standardized Vocabulary Datasets**: 11 production-grade CSV datasets across two distinct tracks:
  - **Zim Foundation**: 10 lesson datasets (Listening 01–06, Reading 01–04) preserved under `Zim/Vocabulary/`.
  - **Study4 Independent Self-Study**: `Study4/Vocabulary/toeic_vocab_list01.csv` (55 words, independently verified against Oxford & Cambridge, 0 errors, 0 warnings).
- **Transparent Progress Tracking**: Memory Bank files stay 100% up to date with every Git commit and Notion Page ID.

