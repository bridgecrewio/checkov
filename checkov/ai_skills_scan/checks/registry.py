from checkov.common.bridgecrew.check_type import CheckType
from checkov.common.checks.base_check_registry import BaseCheckRegistry
from typing import Any, Dict, Tuple


class Registry(BaseCheckRegistry):
    """Registry for ai_skills_scan checks.

    The runner passes the whole file definition as the entity: a dict with a
    single key, the entity type ("ai_skill_file", "ai_agent_config",
    "ai_document" or "ai_script_file"), whose value is the parsed
    configuration of that file.
    """

    def extract_entity_details(self, entity: Dict[str, Any]) -> Tuple[str, str, Dict[str, Any]]:
        entity_type = next(iter(entity))
        conf = entity[entity_type]
        entity_name = str(conf.get("file_name") or entity_type)
        return entity_type, entity_name, conf


registry = Registry(CheckType.AI_SKILLS_SCAN)
