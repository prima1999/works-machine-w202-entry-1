"""Step two was never portable: one excuse, written to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "The README ends there because step two is "
    "'become me, on my laptop, last Tuesday, before the update'."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
