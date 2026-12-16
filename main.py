import os

# One excuse text, 126 characters and 25 words, inside the entry gate.
TEXT = (
    "Sorry, two hours late: my neighbour's car alarm taught the street "
    "Morse code from 4 to 6 a.m.; I fell asleep on the long dash."
)


def main():
    out = os.environ.get("ENTRY_OUT") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
