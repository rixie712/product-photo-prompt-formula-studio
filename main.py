import os

# Sharpened draft: concrete details added.
ENTRY = "FORMULA: Studio e-commerce photo of [product, material, colour] on [background], [angle], [lens], [lighting], [style]; sharp label, true colours, soft shadow, no props. EXAMPLE: a sage ceramic mug on white paper, 45-degree angle, 85mm, softbox, catalogue style."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
