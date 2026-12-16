import os

ENTRY = (
    "Sorry I'm late — I arrived right on time, just at the wrong building, "
    "so I've been punctual somewhere else all morning."
)


def main() -> None:
    # The gate allows at most 180 characters; keep the line honest and short.
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
