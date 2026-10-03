---
name: toeic-vocab-builder
description: Standardizes, enriches, and validates TOEIC vocabulary datasets from raw notes into import-ready 8-column CSV files with embedded synonyms and RFC 4180 compliance.
when_to_use: "Use whenever processing raw vocabulary notes, generating new TOEIC lesson files (e.g. toeic_vocab_listening_lessionXX.csv or reading), or enriching existing vocabulary with synonyms and Cambridge/Oxford definitions. NOT for general grammar lessons without vocabulary CSV output."
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
version: 1.0.0
effort: medium
---

# TOEIC Vocab Builder — Standardized Vocabulary Dataset Pipeline

> Structured, verified, and import-ready vocabulary data. Strict 8-column schema, Oxford/Cambridge definitions, TOEIC synonyms, and zero broken CSV rows.

---

## 1. Overview & Core Invariants

This skill establishes the production-grade pipeline for converting raw vocabulary notes into high-quality CSV datasets compatible with [vocabulary_import_template.csv](file:///D:/toeic/vocabulary/vocabulary_import_template.csv).

### Invariant Rules
1. **Strict 8-Column Schema**:
   `word,phonetic,translation_vi,explanation,example,example_vi,type,group_name`
2. **RFC 4180 Escaping**: Every field containing a comma `,`, newline, or quote `"` MUST be enclosed in double quotes `""`.
3. **Embedded Synonyms Convention (Hướng 1)**: Every `explanation` MUST include 2–3 high-frequency TOEIC synonyms appended in the format:  
   `"{Oxford/Cambridge definition} (Syn: syn1, syn2)"`.
4. **Normalized Taxonomy**: Only 14 standardized part-of-speech types are permitted.

---

## 2. Taxonomy Normalization Dictionary

Map raw user notations to the standardized `type` column:

| User / Raw Notation | Standardized `type` | Description & Example |
| :--- | :--- | :--- |
| `n.`, `noun` | `noun` | Single noun (`president`, `apartment`) |
| `v.`, `verb` | `verb` | Single verb (`attend`, `improve`) |
| `adj.`, `adjective` | `adjective` | Adjective (`scenic`, `available`) |
| `adv.`, `adverb` | `adverb` | Adverb (`actually`, `frequently`) |
| `np`, `phr. n`, `noun phrase` | `phrase` | Compound noun phrase (`dental clinic`, `board meeting`, `budget report`) |
| `vp`, `verb phrase` | `phrase` | Common verb phrase (`have an appointment`, `take a short break`) |
| `phrasal v.` (verb + particle) | `phrasal verb` | True phrasal verbs (`take care of`, `look into`, `check in`) |
| `idiom` | `idiom` | Colloquial idiom (`give someone a hand`) |
| `collocation` | `collocation` | Fixed word partnership |
| `prep.`, `preposition` | `preposition` | Preposition |
| `conj.`, `conjunction` | `conjunction` | Conjunction |
| `pronoun` | `pronoun` | Pronoun |
| `determiner` | `determiner` | Determiner |
| `modal verb` | `modal verb` | Modal verb |

---

## 3. Step-by-Step Execution Protocol

### Step 1: Input Ingestion & Sanitization
- Clean typos, spelling errors, and missing articles in multi-word phrases:
  - *Example*: `have appointment` → `have an appointment`
  - *Example*: `give sb a hand` → `give someone a hand`
- Validate and format International Phonetic Alphabet (IPA) accents:
  - Ensure standard slashes: `/.../`
  - Consistent international IPA symbols (e.g. `/ɑːn ˈbɪznəs/`, `/ˌsiːnɪk ˈruːt/`).

### Step 2: Content Enrichment (Definitions & Synonyms)
- Write concise, precise English definitions suitable for adult learners.
- Identify 2–3 synonyms frequently tested in TOEIC Listening (Part 2 indirect responses, Part 3/4 paraphrasing) and Reading (Part 7 Vocabulary in Context).
- Format:
  ```text
  to be present at an event or meeting (Syn: participate, join)
  ```

### Step 3: Bilingual Contextual Examples
- Author a natural business/everyday scenario sentence for `example`.
- Provide an accurate, natural Vietnamese translation for `example_vi`.

### Step 4: CSV Serialization
- Save file in `vocabulary/` with naming convention:
  - Listening: `vocabulary/toeic_vocab_listening_lession<XX>.csv`
  - Reading: `vocabulary/toeic_vocab_reading_lession<XX>.csv`
- Ensure Header is exact:
  ```csv
  word,phonetic,translation_vi,explanation,example,example_vi,type,group_name
  ```

### Step 5: Automated Validation (Quality Gate)
Run the companion validation script to prove zero column misalignments:
```bash
py .agents/skills/toeic-vocab-builder/scripts/validate_vocab.py vocabulary/<filename>.csv
```

---

## 4. Quality Gate & Common Pitfalls

| Potential Defect | Root Cause | Prevention Rule |
| :--- | :--- | :--- |
| **Shifted Columns** | Comma in `translation_vi` or `explanation` without quotes | Wrap any comma-containing string in `"..."`. |
| **Unrecognized Type** | Using raw abbreviation like `np` or `v.` | Always check against the Taxonomy Dictionary in Section 2. |
| **Missing Synonyms** | Omitting `(Syn: ...)` | Every entry must have high-value TOEIC synonyms for learning expansion. |
| **Non-Standard Group** | Using `Lesson 3` instead of standard pattern | Strict format: `<Listening\|Reading> - Lesson XX` (with two digits, e.g. `01`, `02`, `03`). |

---

## 5. Companion Script Reference

The validation script lives at:
`.agents/skills/toeic-vocab-builder/scripts/validate_vocab.py`

Usage:
```bash
# Validate single file
py .agents/skills/toeic-vocab-builder/scripts/validate_vocab.py vocabulary/toeic_vocab_listening_lession01.csv

# Validate entire directory
py .agents/skills/toeic-vocab-builder/scripts/validate_vocab.py vocabulary/
```
