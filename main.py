import os

# One sentence, petty and dignified: the plant did not die of thirst, it
# resigned after reading the holiday photos it was not in.
LINE = (
    "I did not die while you were on holiday; I resigned after two weeks "
    "of your neighbour watering the plastic plant, praising its resilience, "
    "and walking straight past my dramatic final leaf."
)


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
