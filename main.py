"""Entry: Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt.
"""

# Writes exactly one line (1-199 chars) to /output/entry.txt; deterministic.
import os

LINE = "Your session has expired. Please log in again. The login screen would like you to know your three hours of unsaved work never existed."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
