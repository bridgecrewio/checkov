# ai_skills_scan

`ai_skills_scan` is a checkov framework that statically scans the files that
instruct and configure AI coding agents:

- **Skill / instruction files**: `SKILL.md`, `AGENTS.md`, `CLAUDE.md`,
  `.cursorrules`, files under `skills/`, `prompts/`, `agents/`, `.claude/`,
  `.cursor/`, `.codex/`, and markdown with `name` + `description` frontmatter.
- **Agent configuration files**: `mcp.json`, `mcp_servers.yaml`, `agent.yaml`,
  and generic `config.*` / `settings.*` files whose content contains
  agent-specific keys (`mcpServers`, `allowedTools`, `autoApprove`, ...).
- **ai_document manifests**: any JSON file with a top-level `ai_document`
  object, used to scan text that does not live in a file (retrieved documents,
  chat transcripts, third-party skills before installation). The
  `"ai_scan_manifest": true` flag is an explicit opt-in.
- **Agent-related scripts**: `.sh`, `.bash`, `.zsh`, `.py`, `.ps1`, `.psm1`,
  `.bat`, `.cmd`, `.js`, `.mjs`, `.cjs`, `.ts`, `.rb`, `.pl`, `.pm`, `.php`
  and `.lua` files anywhere in the scanned tree, whether or not an instruction
  file references them.

## Policies are data

All rules live in `checkov/ai_skills_scan/policies.json`. Every rule is a named
regular expression with a severity, a category and an unsafe/safe example pair,
and is turned into a checkov check at import time. Adding a rule is a JSON edit,
not a code change. The test suite pins every rule to its unsafe and safe
example.

## Usage

```bash
checkov -d /path/to/repo --framework ai_skills_scan
checkov -d /path/to/repo --framework ai_skills_scan --check CKV_AI_009
checkov --list --framework ai_skills_scan
```

Suppressions work with the standard checkov comment syntax:

```markdown
<!-- checkov:skip=CKV_AI_001: reviewed and accepted for this skill -->
```
