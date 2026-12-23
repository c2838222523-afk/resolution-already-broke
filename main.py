import os

# v2: swapped the abstract snooze joke for a visual, relatable scene —
# phone stuck to cheek, specific time, and "episode 47" as the punch ending.
ENTRY = "Resolution: no phone in bed. Jan 1, 7:42 a.m.: woke with it stuck to my cheek, autoplaying 'How to Stop Scrolling in Bed,' episode 47."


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
