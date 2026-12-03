import os

# One-line office joke: a single line, well under the 200-character gate,
# written verbatim to /output/entry.txt.
LINE = "Our office has an open-door policy \u2014 mostly because the door fell off in 2019 and facilities keeps marking the ticket \u2018resolved\u2019."

def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
