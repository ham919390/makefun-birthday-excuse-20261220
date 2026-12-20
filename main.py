import os

LINE = "I remembered at 11:58pm, panicked, and spent the last two minutes choosing between 'happy birthday' and 'sorry' — the clock made the decision for me."

def main():
    # Gate guard: exactly one line, at most 200 characters.
    assert LINE and "\n" not in LINE and len(LINE) <= 200
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
