import re

DOCKERFILE_MASK = re.compile(r"^(?:.+\.)?[Dd]ockerfile(?:\..+)?$(?<!\.[Dd]ockerignore)")
CONTAINERFILE_MASK = re.compile(r"^(?:.+\.)?[Cc]ontainerfile(?:\..+)?$(?<!\.[Cc]ontainerignore)")


def is_dockerfile(file: str) -> bool:
    if "ockerfile" not in file and "ontainerfile" not in file:
        # no need to check the full regex, if neither substring could be found
        return False
    return re.fullmatch(DOCKERFILE_MASK, file) is not None or re.fullmatch(CONTAINERFILE_MASK, file) is not None
