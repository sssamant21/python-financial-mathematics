"""Capstone requirements catalog: authored claims, not validation evidence."""

from typing import TypedDict
from collections.abc import Mapping

REQUIREMENTS = {
    "F1": "Validate paired cash flows and domain",
    "F2": "Specify rate convention and time units",
    "F3": "Provide independent benchmarks and checks",
    "F4": "Document tolerances and diagnostics",
    "F5": "Record source, inputs and environment",
    "F6": "Distinguish invalid input, numerical failure and missing evidence",
    "F7": "Report synthetic assumptions, outputs, limitations and review status",
    "F8": "Separate execution, review and approval",
}

ACCEPTANCE = {
    "A1": ("F1", "F2", "F7"),
    "A2": ("F3", "F4"),
    "A3": ("F1", "F2", "F3", "F6"),
    "A4": ("F3", "F4"),
    "A5": ("F5", "F6", "F7"),
    "A6": ("F8",),
    "A7": ("F8",),
}


class Record(TypedDict):
    requirements: dict[str, str]
    source_commit: str | None
    working_tree_dirty: bool | None
    input_reference: str | None
    environment: str | None
    command: str | None
    exit_code: int | None
    result: str | None
    execution: str
    independent_review: str
    approval: str


def pending_record() -> Record:
    """Return a new template without claiming execution or approval."""
    return {
        "requirements": dict(REQUIREMENTS),
        "source_commit": None,
        "working_tree_dirty": None,
        "input_reference": None,
        "environment": None,
        "command": None,
        "exit_code": None,
        "result": None,
        "execution": "not run",
        "independent_review": "pending",
        "approval": "pending",
    }


def missing_fields(record: Mapping[str, object]) -> list[str]:
    """Screen the seven execution fields. A complete record can describe failure."""
    if not isinstance(record, Mapping):
        raise TypeError("expected an evidence mapping")
    missing = []
    for key in ("source_commit", "input_reference", "environment", "command", "result"):
        item = record.get(key)
        if not isinstance(item, str) or not item.strip():
            missing.append(key)
    if type(record.get("working_tree_dirty")) is not bool:
        missing.append("working_tree_dirty")
    if type(record.get("exit_code")) is not int:
        missing.append("exit_code")
    return missing


if __name__ == "__main__":
    record = pending_record()
    print("Requirements:", len(record["requirements"]))
    print("Acceptance criteria:", len(ACCEPTANCE))
    print("Missing execution evidence:", missing_fields(record))
    print("Execution, review and approval are pending in this template.")
