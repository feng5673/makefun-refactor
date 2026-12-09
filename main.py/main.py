"""The funniest commit message after a small refactor touched 214 files."""
import os
# The commit message itself is the entry: 105 characters, one line, no extra output.
RULE = "refactor: touched one file (and its 213 closest friends). All tests pass. Please do not look at the diff."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)
if __name__ == "__main__":
    main()
