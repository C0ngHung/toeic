# 📋 Plan: TOEIC Part 5 Master Course — Content Pipeline

> **Mục đích**: Hướng dẫn chi tiết cho việc soạn, lưu trữ và đồng bộ 12 Chapter của khóa học TOEIC Part 5 lên Notion.
> **Đã được Caelus xác nhận**: 2026-09-12

---

## 1. Quyết định Kiến trúc (Confirmed)

| Quyết định | Phương án chọn | Lý do |
| :--- | :--- | :--- |
| **File local** | 1 Chapter = 1 .md file | Đơn giản, dễ sync, dễ git |
| **Thư mục local** | 350-550/reading/part5/ | Giữ nguyên band folder, thêm subfolder part5/ |
| **File naming** | ch01-word-forms.md, ch02-tenses.md... | Có prefix số thứ tự để sort tự nhiên |
| **Hiển thị đáp án** | Đáp án + giải thích ngay cuối mỗi Section E & F | Ưu tiên learning over testing |
| **Hierarchy Notion** | Reading → Part 5 Master Course → Ch01...Ch12 | Có trang trung gian để scale sau này |

---

## 2. Cấu trúc Thư mục Local

`
d:/toeic/
├── 350-550/
│   ├── listening/
│   └── reading/
│       └── part5/
│           ├── ch01-word-forms.md
│           ├── ch02-tenses.md
│           ├── ch03-active-passive.md
│           ├── ch04-subject-verb-agreement.md
│           ├── ch05-pronouns.md
│           ├── ch06-prepositions.md
│           ├── ch07-conjunctions-transitions.md
│           ├── ch08-gerunds-infinitives.md
│           ├── ch09-participles.md
│           ├── ch10-relative-clauses.md
│           ├── ch11-contextual-vocabulary.md
│           └── ch12-collocations.md
`

---

## 3. Cấu trúc Notion (Page IDs)

| Trang | Page ID |
| :--- | :--- |
| **Toeic** (Root) | 3d9f38a5-696d-8030-a199-e377ce9a3b53 |
| **Listening** | 3d9f38a5-696d-812b-aa92-c76f0a6699ba |
| **Reading** | 3d9f38a5-696d-813b-8e4b-d7b2d9881b53 |
| **TOEIC Part 5 Master Course** | 3d9f38a5-696d-81fc-80f4-d860207b680d |
| Ch01–Ch12 | tạo khi sync từng Chapter |

---

## 4. Template Chuẩn Mỗi Chapter (Sections A-G)

Mỗi file .md tuân thủ cấu trúc bất biến sau:

`
# Chapter XX — [Tên Chủ điểm]

> Tầng: [1/2/3/4] | Độ khó: [Cơ bản/Trung bình/Nâng cao]
> Learning Path dependency: [Chapter cần học trước]

## A. Core Theory
## B. Recognition Rules (Signal Words)
## C. Examples (TOEIC-Style)
## D. Trap Analysis
## E. Practice (30 câu — 3 Level)
## F. Mini Test (20 câu)
## G. Review Sheet
`

---

## 5. Thứ tự Viết & Lộ trình Học (Learning Path)

| Thứ tự viết | Chapter | Tầng | Dependency |
| :---: | :--- | :---: | :--- |
| 1 | Ch01 — Word Forms | 1 | Không có |
| 2 | Ch05 — Pronouns | 1 | Ch01 |
| 3 | Ch02 — Tenses | 1 | Ch01 |
| 4 | Ch04 — Subject-Verb Agreement | 1 | Ch02, Ch05 |
| 5 | Ch03 — Active & Passive Voice | 2 | Ch02, Ch04 |
| 6 | Ch06 — Prepositions | 2 | Ch01 |
| 7 | Ch07 — Conjunctions & Transitions | 2 | Ch01, Ch02 |
| 8 | Ch08 — Gerunds & Infinitives | 2 | Ch02, Ch03 |
| 9 | Ch09 — Participles | 2 | Ch03, Ch08 |
| 10 | Ch10 — Relative Clauses | 3 | Ch01-Ch09 |
| 11 | Ch11 — Contextual Vocabulary | 4 | Ch01-Ch10 |
| 12 | Ch12 — Collocations | 4 | Ch11 |

---

## 6. Workflow Đồng bộ Notion (Per-Chapter)

Bước 1: Tôi soạn file local theo template A-G
Bước 2: Caelus verify file local xác nhận nội dung chính xác
Bước 3: Caelus xác nhận -> Tôi chạy MCP tạo page con trong Part 5 Master Course
Bước 4: Caelus kiểm tra page trên Notion
Bước 5: git commit
Bước 6: Chuyển sang Chapter tiếp theo

---

## 7. Verification Checklist (Per-Chapter)

- [ ] A: Giải thích TOEIC-focused, không phải ngữ pháp học thuật
- [ ] B: Bảng Recognition Rules đầy đủ, có trường hợp đặc biệt
- [ ] C: Ít nhất 3 ví dụ TOEIC-style có phân tích cấu trúc câu
- [ ] D: Ít nhất 3 bẫy điển hình + giải thích tại sao sai
- [ ] E: Đủ 30 câu (10+10+10), có đáp án + giải thích cho mỗi câu
- [ ] F: Đủ 20 câu Mini Test, có đáp án + giải thích
- [ ] G: Review Sheet 1 trang tóm tắt đầy đủ 4 mục

---

## 8. Chapter Status Tracker

| Chapter | File Local | Trạng thái |
| :--- | :--- | :---: |
| Ch01 — Word Forms | ch01-word-forms.md | Chờ |
| Ch02 — Tenses | ch02-tenses.md | Chờ |
| Ch03 — Active & Passive | ch03-active-passive.md | Chờ |
| Ch04 — Subject-Verb Agreement | ch04-subject-verb-agreement.md | Chờ |
| Ch05 — Pronouns | ch05-pronouns.md | Chờ |
| Ch06 — Prepositions | ch06-prepositions.md | Chờ |
| Ch07 — Conjunctions & Transitions | ch07-conjunctions-transitions.md | Chờ |
| Ch08 — Gerunds & Infinitives | ch08-gerunds-infinitives.md | Chờ |
| Ch09 — Participles | ch09-participles.md | Chờ |
| Ch10 — Relative Clauses | ch10-relative-clauses.md | Chờ |
| Ch11 — Contextual Vocabulary | ch11-contextual-vocabulary.md | Chờ |
| Ch12 — Collocations | ch12-collocations.md | Chờ |
