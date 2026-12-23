# The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors
# Writes the entry text (97 characters) to /output/entry.txt.
# OUTPUT_DIR overrides the output directory for local testing only.
import os

TEXT = 'I stopped between floors to give everyone a moment to reconsider pressing every button like that.'

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
