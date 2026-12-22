import os

TEXT = "Since December 1st I have held 43 ornaments, a crooked star and your climbing cat on an empty water bowl - and Santa gets the thank-you card?"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
