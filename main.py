import os

# chen picked option A: the confession breaks itself in real time.
ENTRY = "Resolution: sleep early. Broke it writing this."


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} > 160"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
