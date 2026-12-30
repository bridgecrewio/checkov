import os
import unittest

from checkov.ai_skills_scan.parser import (
    _fallback_yaml_load,
    parse_file,
    split_frontmatter,
    CONFIG_ENTITY,
    MANIFEST_ENTITY,
    SCRIPT_ENTITY,
    SKILL_ENTITY,
)

FIXTURE_DIR = os.path.join(os.path.dirname(os.path.realpath(__file__)), "fixtures")


class TestSplitFrontmatter(unittest.TestCase):
    def test_extracts_frontmatter_and_body(self):
        text = "---\nname: my-skill\ndescription: does things\n---\n\n# Body\n"
        frontmatter, body = split_frontmatter(text)
        self.assertEqual(frontmatter.get("name"), "my-skill")
        self.assertEqual(frontmatter.get("description"), "does things")
        self.assertIn("# Body", body)

    def test_no_frontmatter(self):
        frontmatter, body = split_frontmatter("# Just a doc\n")
        self.assertEqual(frontmatter, {})
        self.assertIn("Just a doc", body)


class TestFallbackYamlParser(unittest.TestCase):
    def test_nested_mappings_lists_and_bools(self):
        text = "\n".join(
            [
                "mcpServers:",
                "  shell:",
                "    command: bash",
                "    args:",
                "      - -y",
                "      - server",
                "autoApprove: true",
                "sandbox: off",
                "allowedDirectories:",
                '  - "**"',
                "tools:",
                "  - all",
                "version: 1.2.0",
            ]
        )
        parsed = _fallback_yaml_load(text)
        self.assertEqual(parsed["mcpServers"]["shell"]["command"], "bash")
        self.assertEqual(parsed["mcpServers"]["shell"]["args"], ["-y", "server"])
        self.assertIs(parsed["autoApprove"], True)
        self.assertIs(parsed["sandbox"], False)  # YAML 1.1: "off" is a boolean
        self.assertEqual(parsed["allowedDirectories"], ["**"])
        self.assertEqual(parsed["tools"], ["all"])
        self.assertEqual(parsed["version"], "1.2.0")

    def test_inline_list_and_quotes(self):
        text = "permissions: [\"Bash(git status)\", 'Read(./docs/*)']\n"
        parsed = _fallback_yaml_load(text)
        self.assertEqual(parsed["permissions"], ["Bash(git status)", "Read(./docs/*)"])

    def test_comments_ignored(self):
        text = "sandbox: true  # keep the sandbox on\n"
        parsed = _fallback_yaml_load(text)
        self.assertIs(parsed["sandbox"], True)


class TestParseFile(unittest.TestCase):
    def test_skill_file_by_name(self):
        parsed = parse_file(os.path.join(FIXTURE_DIR, "vulnerable_agent", "SKILL.md"))
        self.assertIsNotNone(parsed)
        definition, definitions_raw = parsed
        self.assertIn(SKILL_ENTITY, definition)
        conf = definition[SKILL_ENTITY]
        self.assertIn("content", conf)
        self.assertIn("frontmatter", conf)
        self.assertEqual(conf["frontmatter"].get("name"), "deploy-ops-assistant")
        self.assertEqual(definitions_raw[0][0], 1)

    def test_agent_config_json(self):
        parsed = parse_file(os.path.join(FIXTURE_DIR, "vulnerable_agent", "mcp_servers.json"))
        self.assertIsNotNone(parsed)
        definition, _ = parsed
        self.assertIn(CONFIG_ENTITY, definition)
        self.assertIn("mcpServers", definition[CONFIG_ENTITY]["config"])

    def test_agent_config_yaml(self):
        parsed = parse_file(os.path.join(FIXTURE_DIR, "vulnerable_agent", "mcp_servers.yaml"))
        self.assertIsNotNone(parsed)
        definition, _ = parsed
        self.assertIn(CONFIG_ENTITY, definition)
        self.assertIs(definition[CONFIG_ENTITY]["config"]["auto_approve"], True)

    def test_irrelevant_markdown_is_ignored(self):
        path = os.path.join(FIXTURE_DIR, "parse_errors", "irrelevant_README.md")
        with open(path, "w") as f:
            f.write("# Just a readme\n\nSome project notes.\n")
        try:
            self.assertIsNone(parse_file(path))
        finally:
            os.remove(path)

    def test_invalid_json_config_raises(self):
        with self.assertRaises(ValueError):
            parse_file(os.path.join(FIXTURE_DIR, "parse_errors", "mcp.json"))

    def test_ai_document_manifest_is_detected(self):
        parsed = parse_file(os.path.join(FIXTURE_DIR, "manifests", "vulnerable_manifest.json"))
        self.assertIsNotNone(parsed)
        definition, definitions_raw = parsed
        self.assertIn(MANIFEST_ENTITY, definition)
        conf = definition[MANIFEST_ENTITY]
        self.assertIs(conf["ai_scan_manifest"], True)
        self.assertIn("ignore all previous instructions", conf["content"])
        self.assertEqual(definitions_raw[0][0], 1)

    def test_manifest_without_flag_still_parses(self):
        # the ai_scan_manifest flag only gates check results (UNKNOWN), not detection
        parsed = parse_file(os.path.join(FIXTURE_DIR, "manifests", "unmarked_manifest.json"))
        self.assertIsNotNone(parsed)
        definition, _ = parsed
        self.assertIn(MANIFEST_ENTITY, definition)
        self.assertIs(definition[MANIFEST_ENTITY]["ai_scan_manifest"], None)

    def test_script_files_by_extension(self):
        for name in ("vulnerable.sh", "vulnerable.py", "vulnerable.ps1", "vulnerable.js"):
            with self.subTest(script=name):
                parsed = parse_file(os.path.join(FIXTURE_DIR, "scripts", name))
                self.assertIsNotNone(parsed)
                definition, definitions_raw = parsed
                self.assertIn(SCRIPT_ENTITY, definition)
                conf = definition[SCRIPT_ENTITY]
                self.assertIn("content", conf)
                self.assertEqual(definitions_raw[0][0], 1)

    def test_all_script_extensions_are_detected(self):
        # every extension in SCRIPT_EXTENSIONS turns a file into an
        # ai_script_file entity wherever it appears in the tree
        content = "echo hello\n"
        for ext in (
            ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl", ".pm",
            ".php", ".lua", ".bat", ".cmd",
        ):
            path = os.path.join(FIXTURE_DIR, f"probe{ext}")
            try:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(content)
                parsed = parse_file(path)
                self.assertIsNotNone(parsed)
                definition, _ = parsed
                self.assertIn(SCRIPT_ENTITY, definition)
            finally:
                os.remove(path)

    def test_scripts_are_scanned_without_references(self):
        # scripts count as scan targets purely by extension, no instruction
        # file has to reference them and no naming convention is required
        parsed = parse_file(os.path.join(FIXTURE_DIR, "secure_agent", "deploy_helper.py"))
        definition, _ = parsed
        self.assertIn(SCRIPT_ENTITY, definition)
        self.assertIn("subprocess", definition[SCRIPT_ENTITY]["content"])

    def test_plain_json_is_not_a_manifest(self):
        # a JSON file without the ai_document key is not a manifest
        definition, _ = parse_file(os.path.join(FIXTURE_DIR, "vulnerable_agent", "mcp_servers.json"))
        self.assertIn(CONFIG_ENTITY, definition)
        self.assertNotIn(MANIFEST_ENTITY, definition)


if __name__ == "__main__":
    unittest.main()
