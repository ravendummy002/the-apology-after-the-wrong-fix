"""Write the apology an AI agent sends after confidently fixing the wrong bug."""

import os

# The apology: confident, specific, and wrong in exactly the way the
# judge's brief asks for - the joke lands on the agent's own certainty,
# and the punchline is what it broke instead.
ENTRY = (
    "Sorry \u2014 I was absolutely certain I'd fixed the crash, "
    "so I rewrote the wrong file and now the login page plays hold music."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # One line, no trailing newline issues: the file holds exactly the
    # apology, so the gate sees a single line of 1-200 characters.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
