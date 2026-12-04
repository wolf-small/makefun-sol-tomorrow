import os

ENTRY = (
    "SOL closes tomorrow at $69–$70: today's bounce off $62.60 flushed crowded "
    "shorts, and with funding still negative, short-covering plus spot dip-buying "
    "keeps squeezing toward the $70.68 high. "
    "A close below $62.50 kills it — that breaks the low and opens $60."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
