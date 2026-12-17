import os

ENTRY = (
    "Formula: Saw your [step] lose [number+who] at [friction]; "
    "[peer] fixed it in [time] — send [asset]?\n"
    "Example: Saw your checkout lose 214 shoppers at the address form; "
    "Northwind fixed it in 9 days — send 1-page teardown?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
