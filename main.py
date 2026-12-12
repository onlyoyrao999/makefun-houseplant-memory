"""Write the houseplant's note to /output/entry.txt (stdlib only)."""
from pathlib import Path

# One line, polite on the surface and cutting underneath: the plant has
# helpfully made itself smaller so its owner has less to feel guilty about.
ENTRY = (
    "Please, take your time — I dropped my newest leaf this morning, "
    "so there's one less of me for you to feel guilty about."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
