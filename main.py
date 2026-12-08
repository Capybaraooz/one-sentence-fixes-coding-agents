"""Write one system-prompt line that fixes a real coding-agent failure mode.

The line targets the broken verification loop: an agent that reports a fix
as done without ever running the project's own tests.
"""

import os

LINE = "After every change, run the project's own tests and quote their result before reporting success — never claim a fix works from memory."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
