import os

SENTENCE = (
    "Bloom the seasoning in smoking-hot sesame oil with garlic, then toss in "
    "the drained noodles and a splash of starchy water until every strand is "
    "glossy, fiery and deeply savory."
)

def main() -> None:
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
