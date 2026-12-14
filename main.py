"""Write the funniest one-line late excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — the bus driver stopped for a lost tourist, "
    "then made us all vote on whether her hotel was 'near the big clock,' "
    "and democracy chose wrong."
)


def main() -> None:
    # The gate accepts 1 to 160 characters; fail loudly rather than
    # write an entry that would be scored invalid.
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-160")
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(temp_path, 0o644)
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
