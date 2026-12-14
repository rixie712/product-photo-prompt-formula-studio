import os

# One reusable fill-in prompt formula plus one filled example for studio e-commerce product photos.
ENTRY = "FORMULA: Studio e-commerce photo of [product, material, colour] on [background], [angle], [lens], [lighting], [style]; sharp label, true colours, soft contact shadow, no props, no hands, no text. Swap only the brackets.\nEXAMPLE: Studio e-commerce photo of a matte sage ceramic mug on warm white seamless paper, 45-degree hero angle, 85mm lens, large softbox from upper left plus white bounce card, clean premium catalogue style; sharp glaze, true colour, soft contact shadow, no props, no hands, no text."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
