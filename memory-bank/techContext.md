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
- **File Formats**:
  - GitHub-flavored Markdown (`.md`)
  - Optional YAML frontmatter for note metadata

---

## 3. Version Control & Constraints
- **VCS**: Git (Local repository initialized, no remote sync required).
- **Constraints**:
  - No secret tokens or Notion API keys committed to git (managed via `.env` or MCP environment config, protected by `.gitignore`).
  - Clean separation between verified study material and temporary scratch/draft notes.
