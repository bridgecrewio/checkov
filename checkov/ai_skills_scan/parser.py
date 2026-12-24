from __future__ import annotations

import json
import logging
import os
import re
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

SKILL_ENTITY = "ai_skill_file"
CONFIG_ENTITY = "ai_agent_config"
MANIFEST_ENTITY = "ai_document"
SCRIPT_ENTITY = "ai_script_file"

# Script files scanned wherever they appear in the scanned tree, whether or
# not an instruction file references them
SCRIPT_EXTENSIONS = {
    ".sh", ".bash", ".zsh",           # shell
    ".py",                             # python
    ".ps1", ".psm1", ".bat", ".cmd",   # windows / powershell
    ".js", ".mjs", ".cjs", ".ts",      # javascript / typescript
    ".rb",                             # ruby
    ".pl", ".pm",                      # perl
    ".php",                            # php
    ".lua",                            # lua
}

# Top-level key of an ai_document manifest file (see ai_checks.py prototype):
# {"ai_document": {"ai_scan_manifest": true, "content": "<text to scan>"}}
MANIFEST_KEY = "ai_document"

# Files that are treated as AI agent skill/instruction documents, by name
SKILL_FILE_NAMES = {
    "skill.md",
    "agents.md",
    "agent.md",
    "claude.md",
    "gpt.md",
    "cursorrules",
    ".cursorrules",
    ".clinerules",
    "instructions.md",
    "system.md",
    "system_prompt.md",
    "prompt.md",
    "prompts.md",
    "welcome.md",
}

# Directories whose .md/.mdc/.txt content is treated as agent instructions
SKILL_DIR_NAMES = {"skills", "prompts", "agents", "instructions", ".claude", ".cursor", ".codex"}

# Files that are always treated as AI agent configuration, by name
CONFIG_FILE_NAMES = {
    "mcp.json",
    "mcp_config.json",
    "mcp_servers.json",
    "mcp_servers.yaml",
    "claude_desktop_config.json",
    "agent.json",
    "agent.yaml",
    "agent_config.json",
    "agent_config.yaml",
}

# Generic file names that only count as agent configuration when the content
# also looks like one (see STRONG/WEAK config keys below)
GENERIC_CONFIG_FILE_NAMES = {"config.json", "config.yaml", "settings.json", "settings.yaml"}

# Keys that strongly indicate an AI agent configuration file
STRONG_CONFIG_KEYS = {
    "mcpservers",
    "mcp_servers",
    "autoapprove",
    "auto_approve",
    "autoaccept",
    "auto_accept",
    "alwaysallow",
    "always_allow",
    "approvalmode",
    "approval_mode",
    "allowedtools",
    "allowed_tools",
    "systemprompt",
    "system_prompt",
    "safemode",
    "safe_mode",
    "enableallprojectmcpservers",
    "enable_all_project_mcp_servers",
    "dangerouslyallowall",
}

# Keys that weakly indicate an AI agent configuration file
WEAK_CONFIG_KEYS = {
    "tools",
    "permissions",
    "sandbox",
    "agents",
    "skills",
    "model",
    "provider",
    "commands",
    "capabilities",
    "allowed_paths",
    "allowedpaths",
    "allowed_directories",
    "alloweddirectories",
    "filesystem",
    "network",
}

MAX_FILE_SIZE_BYTES = 1_000_000


def _read_text(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


# --------------------------------------------------------------------------- #
# Frontmatter parsing (markdown skill files)
# --------------------------------------------------------------------------- #
def split_frontmatter(text: str) -> Tuple[Dict[str, Any], str]:
    """Split YAML frontmatter from a markdown document.

    Returns (frontmatter_dict, body). If there is no frontmatter an empty dict
    is returned and the body is the whole text.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            raw_fm = "\n".join(lines[1:idx])
            body = "\n".join(lines[idx + 1 :])
            frontmatter = _parse_yaml(raw_fm) or {}
            if not isinstance(frontmatter, dict):
                frontmatter = {}
            return frontmatter, body
    return {}, text


# --------------------------------------------------------------------------- #
# Minimal YAML parsing (fallback when PyYAML is not installed)
# --------------------------------------------------------------------------- #
def _parse_scalar(raw: str) -> Any:
    s = raw.strip()
    if not s or s == "~" or s.lower() in ("null", "none"):
        return None
    low = s.lower()
    if low in ("true", "yes", "on"):
        return True
    if low in ("false", "no", "off"):
        return False
    if len(s) >= 2 and s[0] == s[-1] and s[0] in ("'", '"'):
        return s[1:-1]
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in re.split(r",(?![^\[]*\])", inner)]
    try:
        return int(s)
    except ValueError:
        pass
    try:
        return float(s)
    except ValueError:
        pass
    return s


def _strip_comment(line: str) -> str:
    """Remove a trailing YAML comment, respecting simple quotes."""
    in_single = False
    in_double = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1] in (" ", "\t"):
                return line[:idx]
    return line


def _fallback_yaml_load(text: str) -> Optional[Dict[str, Any]]:
    """Parse a simple YAML subset (nested mappings, block lists, scalars).

    Returns None if the text cannot be parsed with this limited parser.
    """
    tokens: List[Tuple[int, str]] = []
    for raw_line in text.splitlines():
        line = _strip_comment(raw_line.rstrip("\n"))
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        content = line.strip()
        if content.startswith("---") or content.startswith("..."):
            continue
        tokens.append((indent, content))
    if not tokens:
        return {}
    try:
        value, _ = _parse_block(tokens, 0, tokens[0][0])
    except Exception:
        return None
    return value if isinstance(value, dict) else None


def _parse_block(tokens: List[Tuple[int, str]], start: int, indent: int) -> Tuple[Any, int]:
    if start >= len(tokens):
        return None, start
    if tokens[start][1].startswith("- ") or tokens[start][1] == "-":
        return _parse_sequence(tokens, start, indent)
    return _parse_mapping(tokens, start, indent)


def _parse_sequence(tokens: List[Tuple[int, str]], start: int, indent: int) -> Tuple[List[Any], int]:
    result: List[Any] = []
    i = start
    while i < len(tokens) and tokens[i][0] >= indent:
        tok_indent, content = tokens[i]
        if tok_indent > indent:
            raise ValueError(f"unexpected indent at line: {content}")
        if not (content.startswith("- ") or content == "-"):
            break
        inline = content[1:].strip()
        i += 1
        if not inline:
            child, i = _parse_block(tokens, i, indent + 1)
            result.append(child)
            continue
        if re.match(r"^[A-Za-z0-9_\"'.\-]+:(?:\s|$)", inline) or inline.startswith("{"):
            # mapping that started on the sequence item line
            virtual: List[Tuple[int, str]] = [(0, inline)]
            while i < len(tokens) and tokens[i][0] > indent:
                virtual.append((tokens[i][0] - indent - 2, tokens[i][1]))
                i += 1
            child, _ = _parse_block(virtual, 0, 0)
            result.append(child)
        else:
            result.append(_parse_scalar(inline))
    return result, i


def _parse_mapping(tokens: List[Tuple[int, str]], start: int, indent: int) -> Tuple[Dict[str, Any], int]:
    result: Dict[str, Any] = {}
    i = start
    while i < len(tokens) and tokens[i][0] >= indent:
        tok_indent, content = tokens[i]
        if tok_indent > indent:
            raise ValueError(f"unexpected indent at line: {content}")
        if content.startswith("- ") or content == "-":
            break
        m = re.match(r"^([A-Za-z0-9_\-\"'. ]+):(?:\s+(.*))?$", content)
        if not m:
            raise ValueError(f"cannot parse line: {content}")
        key = str(_parse_scalar(m.group(1)))
        rest = m.group(2)
        i += 1
        if rest:
            result[key] = _parse_scalar(rest)
        else:
            if i < len(tokens) and tokens[i][0] > indent:
                child, i = _parse_block(tokens, i, tokens[i][0])
                result[key] = child
            else:
                result[key] = None
    return result, i


def _parse_yaml(text: str) -> Optional[Dict[str, Any]]:
    """Parse YAML using PyYAML when available, else the built-in fallback."""
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(text)
        if data is None:
            return {}
        return data if isinstance(data, dict) else None
    except ImportError:
        return _fallback_yaml_load(text)
    except Exception:
        return None


# --------------------------------------------------------------------------- #
# File identification
# --------------------------------------------------------------------------- #
def _looks_like_agent_config(name: str, text: str) -> bool:
    if name in CONFIG_FILE_NAMES:
        return True
    if name in GENERIC_CONFIG_FILE_NAMES:
        parsed = _parse_yaml(text)
        if not isinstance(parsed, dict):
            return False
        keys = {str(k).strip().lower().replace("-", "_") for k in parsed.keys()}
        if keys & STRONG_CONFIG_KEYS:
            return True
        return len(keys & WEAK_CONFIG_KEYS) >= 2
    return False


def _looks_like_skill_file(file_path: str, text: str) -> bool:
    name = os.path.basename(file_path).lower()
    ext = os.path.splitext(name)[1].lower()
    parent = os.path.basename(os.path.dirname(os.path.abspath(file_path))).lower()

    if name in SKILL_FILE_NAMES:
        return True
    if parent in SKILL_DIR_NAMES and ext in (".md", ".mdc", ".markdown", ".txt"):
        return True
    if ext in (".md", ".mdc", ".markdown"):
        frontmatter, _ = split_frontmatter(text)
        if frontmatter and isinstance(frontmatter, dict):
            normalized = {str(k).strip().lower().replace("-", "_") for k in frontmatter.keys()}
            if {"name", "description"}.issubset(normalized):
                return True
    if ext == ".mdc":
        # cursor rule files: frontmatter with a description key
        frontmatter, _ = split_frontmatter(text)
        if frontmatter and isinstance(frontmatter, dict) and any(
            str(k).strip().lower() == "description" for k in frontmatter.keys()
        ):
            return True
    return False


# --------------------------------------------------------------------------- #
# Main entry point used by the runner
# --------------------------------------------------------------------------- #
def parse_file(file_path: str) -> Optional[Tuple[Dict[str, Any], List[Tuple[int, str]]]]:
    """Parse a file into an ai_skills_scan definition.

    Returns (definition, definitions_raw) where:
      * definition is {entity_type: conf} - entity_type is "ai_skill_file",
        "ai_agent_config", "ai_document" or "ai_script_file" and conf is the
        parsed file configuration
      * definitions_raw is a list of (line_number, line_text) tuples (1-based)

    Returns None when the file is not relevant for this framework.
    Raises ValueError when the file is an agent configuration but cannot be parsed.
    """
    try:
        if os.path.getsize(file_path) > MAX_FILE_SIZE_BYTES:
            logger.debug("skipping oversized file %s", file_path)
            return None
    except OSError:
        return None

    name = os.path.basename(file_path).lower()
    ext = os.path.splitext(name)[1].lower()

    if ext in (".md", ".mdc", ".markdown", ".txt") or name in SKILL_FILE_NAMES:
        text = _read_text(file_path)
        if not _looks_like_skill_file(file_path, text):
            return None
        lines = text.splitlines()
        frontmatter, _ = split_frontmatter(text)
        conf: Dict[str, Any] = {
            "file_name": os.path.basename(file_path),
            "file_path": file_path,
            "content": text,
            "lines": lines,
            "frontmatter": frontmatter if isinstance(frontmatter, dict) else {},
        }
        conf["__startline__"] = 1
        conf["__endline__"] = len(lines)
        return {SKILL_ENTITY: conf}, [(n, line) for n, line in enumerate(lines, start=1)]

    if ext in SCRIPT_EXTENSIONS:
        text = _read_text(file_path)
        lines = text.splitlines()
        conf: Dict[str, Any] = {
            "file_name": os.path.basename(file_path),
            "file_path": file_path,
            "content": text,
            "lines": lines,
        }
        conf["__startline__"] = 1
        conf["__endline__"] = len(lines)
        return {SCRIPT_ENTITY: conf}, [(n, line) for n, line in enumerate(lines, start=1)]

    if ext == ".json":
        text = _read_text(file_path)
        parsed = None
        json_error: Optional[Exception] = None
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError as e:
            json_error = e
        if isinstance(parsed, dict) and isinstance(parsed.get(MANIFEST_KEY), dict):
            doc = parsed[MANIFEST_KEY]
            content = doc.get("content")
            if not isinstance(content, str):
                content = ""
            lines = content.splitlines()
            conf: Dict[str, Any] = {
                "file_name": os.path.basename(file_path),
                "file_path": file_path,
                "content": content,
                "lines": lines,
                MANIFEST_KEY: doc,
                "ai_scan_manifest": doc.get("ai_scan_manifest"),
            }
            conf["__startline__"] = 1
            conf["__endline__"] = len(lines)
            return {MANIFEST_ENTITY: conf}, [(n, line) for n, line in enumerate(lines, start=1)]
        if not _looks_like_agent_config(name, text):
            return None
        if parsed is None:
            raise ValueError(f"invalid JSON in agent configuration file: {json_error}")
        if not isinstance(parsed, dict):
            raise ValueError("agent configuration file is not an object")
        lines = text.splitlines()
        conf = {
            "file_name": os.path.basename(file_path),
            "file_path": file_path,
            "content": text,
            "lines": lines,
            "config": parsed,
        }
        conf["__startline__"] = 1
        conf["__endline__"] = len(lines)
        return {CONFIG_ENTITY: conf}, [(n, line) for n, line in enumerate(lines, start=1)]

    if ext in (".yaml", ".yml"):
        text = _read_text(file_path)
        if not _looks_like_agent_config(name, text):
            return None
        parsed = _parse_yaml(text)
        if parsed is None:
            raise ValueError("could not parse YAML agent configuration file")
        if not isinstance(parsed, dict):
            raise ValueError("agent configuration file is not an object")
        lines = text.splitlines()
        conf = {
            "file_name": os.path.basename(file_path),
            "file_path": file_path,
            "content": text,
            "lines": lines,
            "config": parsed,
        }
        conf["__startline__"] = 1
        conf["__endline__"] = len(lines)
        return {CONFIG_ENTITY: conf}, [(n, line) for n, line in enumerate(lines, start=1)]

    return None

# --------------------------------------------------------------------------- #
# ai_document manifest helpers
# --------------------------------------------------------------------------- #
def is_manifest(data: Any) -> bool:
    """True when parsed JSON follows the ai_document manifest format."""
    return isinstance(data, dict) and isinstance(data.get(MANIFEST_KEY), dict)
