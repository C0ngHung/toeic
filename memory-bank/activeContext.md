# Active Context

## 1. Current State (Session Saved & Ready to Resume)
- **Completed Milestone**: **TOEIC 800+ Part 5 Master Course** (12/12 Chapters, 100% completed & synced).
  - *Ch08 Upgrade (2026-10-17)*: Bổ sung 10 động từ nền tảng band 350-550 (`enjoy, practice, miss, keep, want, need, choose, learn, seem, appear`), tích hợp chuyên đề 7 động từ không đổi nghĩa (`begin, start, continue, like, love, hate, prefer`), 3 bẫy ETS 800+ (`would like/prefer`, `prefer A to B`, quy tắc *horror aequi*), bổ sung **Sơ đồ phản xạ thực chiến 3 bước (3-Step Exam Decision Tree)** vào Section G, và đồng bộ trực tiếp toàn diện lên Notion (`3d9f38a5-696d-81cf-89ce-c1cb786692b9`).
- **Recent Milestone Added**: **TOEIC Vocabulary Pipeline & Custom Skill** (`toeic-vocab-builder`).
  - Created skill: `.agents/skills/toeic-vocab-builder/SKILL.md`.
  - Created companion script: `.agents/skills/toeic-vocab-builder/scripts/validate_vocab.py`.
  - Generated & Standardized Datasets:
    - `toeic_vocab_listening_lession01.csv` (16 words, enriched with TOEIC synonyms)
    - `toeic_vocab_listening_lession02.csv` (15 words, enriched with TOEIC synonyms)
    - `toeic_vocab_listening_lession03.csv` (20 words, enriched with TOEIC synonyms)
    - `toeic_vocab_listening_lession04.csv` (49 words, enriched with TOEIC synonyms, validated & committed `2c6ab63`)
    - `toeic_vocab_listening_lession05.csv` (31 items, enriched with TOEIC synonyms, validated 0 errors 0 warnings)
    - `toeic_vocab_listening_lession06.csv` (24 items / 25 entries, enriched with Oxford/Cambridge definitions & TOEIC synonyms, validated 0 errors 0 warnings)
    - `toeic_vocab_reading_lession01.csv` (29 words, enriched with TOEIC synonyms)
    - `toeic_vocab_reading_lession02.csv` (15 words, enriched with TOEIC synonyms)
    - `toeic_vocab_reading_lession03.csv` (28 words, enriched with TOEIC synonyms)
    - `toeic_vocab_reading_lession04.csv` (29 words, enriched with Oxford/Cambridge definitions & TOEIC synonyms, validated 0 errors 0 warnings)
    - `Study4/Vocabulary/toeic_vocab_list01.csv` (55 words, independently verified against Oxford Learner's Dictionaries & Cambridge Dictionary, embedded synonyms, group_name `List 01`, validated 0 errors 0 warnings)
    - `Study4/Vocabulary/toeic_vocab_list02.csv` (55 words, independently verified against Oxford Learner's Dictionaries & Cambridge Dictionary, embedded synonyms, group_name `List 02`, validated 0 errors 0 warnings)
    - `Study4/Vocabulary/toeic_vocab_list03.csv` (55 words, independently verified against Oxford Learner's Dictionaries & Cambridge Dictionary, embedded synonyms, group_name `List 03`, validated 0 errors 0 warnings)
    - `Study4/Vocabulary/toeic_vocab_list04.csv` (55 words, independently verified against Oxford Learner's Dictionaries & Cambridge Dictionary, embedded synonyms, group_name `List 04`, validated 0 errors 0 warnings)
    - `Study4/Vocabulary/toeic_vocab_list05.csv` (55 words, independently verified against Oxford Learner's Dictionaries & Cambridge Dictionary, embedded synonyms, group_name `List 05`, validated 0 errors 0 warnings)
  - Quality Validation: 15 dataset files passed 8-column schema, RFC 4180 escaping, taxonomy constraints, and embedded synonyms verification (0 errors, 0 warnings). Validator regex upgraded to support `List \d+` pattern.

---

## 2. Current Workspace State
- `Study4/Vocabulary/`: Contains `toeic_vocab_list01.csv`, `toeic_vocab_list02.csv`, `toeic_vocab_list03.csv`, `toeic_vocab_list04.csv`, `toeic_vocab_list05.csv` and `vocabulary_import_template.csv`.
- `Zim/Vocabulary/`: Preserves all 10 foundation lesson files (Listening 01–06, Reading 01–04) and template.

---

## 3. Next Steps / Pipeline
1. Tiếp tục danh sách từ vựng Study4 tiếp theo (`toeic_vocab_list06.csv`...) hoặc các bài Zim còn lại bằng skill `toeic-vocab-builder`.
2. Hoặc triển khai tiếp các Milestone lớn:
   - Part 6 Master Course (Text Completion)
   - Part 7 Reading Strategies (Đọc hiểu văn bản thương mại)
   - Part 1 & 2 Listening Foundation (Phản xạ ngữ âm & bẫy nghe)
3. Xây dựng Vocab Practice App trên branch `feature/vocab-practice-app`.

