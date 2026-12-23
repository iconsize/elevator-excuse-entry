# The elevator finally gets to explain itself.
# --- setup -------------------------------------------------------------
import os
from pathlib import Path

# --- the excuse --------------------------------------------------------
TEXT = (
    "I stopped between floors to give everyone a moment to reconsider "
    "pressing every button like that."
)


# --- delivery ----------------------------------------------------------
def emit() -> None:
    # Honour OUTPUT_DIR so tests never touch the real /output.
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
