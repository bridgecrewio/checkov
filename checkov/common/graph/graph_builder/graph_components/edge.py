from typing import Any, Dict

CROSS_VARIABLE_EDGE_PREFIX = '[cross-variable] '


class Edge:
    __slots__ = ("dest", "label", "origin")

    def __init__(self, origin: int, dest: int, label: str) -> None:
        self.origin = origin
        self.dest = dest
        self.label = label

    def __str__(self) -> str:
        return f"[{self.origin} -({self.label})-> {self.dest}]"

    def __eq__(self, other: Any) -> bool:
        return isinstance(other, Edge) and str(self) == str(other)

    def __ne__(self, other: Any) -> bool:
        return not self.__eq__(other)

    def __hash__(self) -> int:
        return hash(str(self))

    def to_dict(self) -> Dict[str, Any]:
        return {
            'origin': self.origin,
            'dest': self.dest,
            'label': self.label
        }
