"""One Line, Real Laughs: Life With AI Assistants — make.fun entry.

One original funny line about daily life with AI assistants, capped
at 140 characters. Drafts considered included saying please to
software, an assistant scheduling a more sincere apology, and a
to-do list gaining citations and a pep talk. The pick below won on
freshness: the assistant has learned the owner's voice so well that
family now answers the drafts. Specific, warm, and quietly alarming.
"""

import os

LINE = (
    "My AI assistant writes like me so well that my mom "
    "now replies to its drafts instead of me."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise SystemExit("entry must be one non-blank line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        if fh.read() != LINE:
            raise SystemExit("entry file does not hold exactly the line")
    print(f"wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()
