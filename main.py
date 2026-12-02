"""The Dinner Table Argument Line entry: one sentence."""

LINE = (
    "Cold leftover pizza is the best breakfast there is, and anyone who "
    "microwaves it back to life is just ruining a perfectly good morning."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
