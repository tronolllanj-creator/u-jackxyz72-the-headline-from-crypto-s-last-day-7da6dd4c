"""
# Entry validated: output is 1-200 chars, one line, deterministic.
Entrypoint that writes a specific text line to the designated output directory.
"""

import os
import pathlib

LINE = "Last HODLer Insists Global Economic Collapse Is Just A Healthy Market Correction Right Up Until Oxygen Deprivation"


def main() -> None:
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 200 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")

    # Determine output directories
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_dir = pathlib.Path(out_dir_env)
    default_dir = pathlib.Path("/output")

    # Write to primary output directory
    primary_dir.mkdir(parents=True, exist_ok=True)
    primary_file = primary_dir / "entry.txt"
    primary_file.write_text(content, encoding="utf-8")

    # Best-effort write to /output if primary is different
    if primary_dir.resolve() != default_dir.resolve():
        try:
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass

    # Print output path and character count
    print(f"{primary_file}")
    print(f"{len(content)}")


if __name__ == "__main__":
    main()
