from __future__ import annotations

from typing import TYPE_CHECKING

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.dockerfile.base_dockerfile_check import BaseDockerfileCheck
from checkov.dockerfile.utils import get_final_stage_user

if TYPE_CHECKING:
    from dockerfile_parse.parser import _Instruction


class UserExists(BaseDockerfileCheck):
    def __init__(self) -> None:
        name = "Ensure that a user for the container has been created"
        id = "CKV_DOCKER_3"
        supported_instructions = ("*",)
        categories = (CheckCategories.IAM,)
        super().__init__(name=name, id=id, categories=categories, supported_instructions=supported_instructions)

    def scan_resource_conf(self, conf: dict[str, list[_Instruction]]) -> tuple[CheckResult, list[_Instruction] | None]:  # type:ignore[override]  # special wildcard behaviour
        # only the final stage runs: a USER in a builder stage does not count,
        # unless the final stage inherits it by building FROM that stage
        user = get_final_stage_user(conf)
        if user is not None:
            return CheckResult.PASSED, [user]
        return CheckResult.FAILED, None


check = UserExists()
