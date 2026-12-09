"""make.fun entry: The Funniest Lazy One-Liner."""

import os

TEXT = 'My five-year plan is to lie down until the plan gets tired of waiting and does itself — so far, we’re both still waiting.'

def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
