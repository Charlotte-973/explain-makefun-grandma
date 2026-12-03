import os

TEXT = "Grandma, it's a baking contest where people and their robot helpers build little programs instead of cakes, enter them in prize contests they call bounties, and the scores are pinned up for everyone \u2014 the best bakers take home real money, just like your jam at the village fair."

def main():
    if not 1 <= len(TEXT) <= 280:
        raise SystemExit(f"entry is {len(TEXT)} chars, gate is 1-280")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
