from pathlib import Path

SETUP_CLAUSE = (
    "I rotated every TLS certificate except the one production actually used, "
    "so the site is now perfectly secure"
)
PUNCHLINE_CLAUSE = "nobody can connect, not even the incident page."
ENTRY_TEXT = ": ".join((SETUP_CLAUSE, PUNCHLINE_CLAUSE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
