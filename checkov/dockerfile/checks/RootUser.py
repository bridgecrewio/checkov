from __future__ import annotations

from typing import TYPE_CHECKING

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.dockerfile.base_dockerfile_check import BaseDockerfileCheck
from checkov.dockerfile.utils import get_final_stage_user, is_root_user

if TYPE_CHECKING:
    from dockerfile_parse.parser import _Instruction


class RootUser(BaseDockerfileCheck):
    def __init__(self) -> None:
        name = "Ensure the last USER is not root"
        id = "CKV_DOCKER_8"
        supported_instructions = ("*",)
        categories = (CheckCategories.APPLICATION_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_instructions=supported_instructions)

    def scan_resource_conf(self, conf: dict[str, list[_Instruction]]) -> tuple[CheckResult, list[_Instruction] | None]:  # type:ignore[override]  # special wildcard behaviour
        # evaluate the effective user of the final stage, which may be
        # inherited from an earlier stage via FROM <stage>
        last_user = get_final_stage_user(conf)
        if last_user is None:
            # no USER applies to the final stage; CKV_DOCKER_3 reports that
            return CheckResult.UNKNOWN, None
        if is_root_user(last_user["value"]):
            return CheckResult.FAILED, [last_user]

        return CheckResult.PASSED, [last_user]


check = RootUser()
