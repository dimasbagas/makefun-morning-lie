import os
LINE = "Tonight I'll sleep early, I whisper at 7 a.m. to the same ceiling that watched me scroll until 2."
def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()

# Entry writes /output/entry.txt per brief.
