import os


LINE = (
    "You trade daylight for a glowing rectangle, burn the pay on rent and "
    "dates who vanish, then beg me for love \u2014 3/10, but your can-opener "
    "skills keep you employed."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
