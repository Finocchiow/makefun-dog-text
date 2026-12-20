"""Write the one-line entry for the make.fun bounty to /output/entry.txt."""
import os

LINE = "You left at 8:00. It is 8:04. I have forgiven you twice and reported you missing to the cat."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
