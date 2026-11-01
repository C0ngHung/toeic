# Tech Context

## 1. Operating Environment & Tooling
- **OS**: Windows
- **Shell**: PowerShell (`pwsh`)
- **IDE / Environment**: Antigravity IDE / VS Code
- **Agent Toolkit**: Antigravity Kit (`@vudovn/ag-kit`) configured in `.agents/`

---

## 2. Dependencies & Integrations
- **Active MCP Servers**:
  - `context7` (`@upstash/context7-mcp`)
  - `notion` (`easy-notion-mcp` via `.agents/mcp_config.json`, linked to root page "Toeic" `3d9f38a5-696d-8030-a199-e377ce9a3b53`)
- **CLI & Script Tooling**:
  - `npx -y --package easy-notion-mcp easy-notion page create --title "..." --parent "..." --icon "..." --markdown-file "..."`
  - Python runtime (`py`) running `.agents/skills/toeic-vocab-builder/scripts/validate_vocab.py` for dataset validation.
- **File Formats & Quality Constraints**:
  - GitHub-flavored Markdown (`.md`) in UTF-8 encoding.
  - Zero HTML tags (`<br>` replaced with pure markdown or table formatting).
  - Pure Unicode arrows (`→`, `←`, `≥`, `≤`) instead of unescaped LaTeX math formulas (`$$` or `$\rightarrow$`) to avoid parser corruption.
  - CSV files: UTF-8 / UTF-8 with BOM (`utf-8-sig`), RFC 4180 compliant escaping.


---

## 3. Version Control & Operational Guardrails
- **VCS**: Git (working branch `feature/vocab-practice-app`, base branch `main`).
- **Guardrails**:
  - Never commit or push directly to `main` — always use dedicated feature branches.
  - Never add new dependencies without explicit justification and permission from Caelus.
  - No secret tokens or Notion API keys committed to git (kept in session environments or `.gitignore` protected configs).
  - Separation of concerns: Local files act as the permanent SSOT. Notion acts as the interactive presentation layer. Distinct namespaces for `Study4/` and `Zim/`.

