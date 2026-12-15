"""Write the running-late excuse for the make.fun bounty."""

import os

ENTRY = (
    "I was on time until my GPS routed me past a bakery; "
    "I am now late, but I arrive bearing croissants and no defense."
)

MAX_CHARS = 200


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")


def main() -> None:
    # Late, but arriving with pastry as evidence and as a bribe.
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
