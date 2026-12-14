import os

# Lighting, background, angle, lens and style are locked slots, never guesses.
FORMULA = (
    "FORMULA: Studio e-commerce photo of [product, material, colour] on "
    "[background], [angle], [lens], [lighting], [style]; sharp label, true "
    "colours, soft contact shadow, no props, no hands, no text. "
    "Swap only the brackets."
)
EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug on warm "
    "white seamless paper, 45-degree hero angle, 85mm lens, large softbox "
    "from upper left plus white bounce card, clean premium catalogue style; "
    "sharp glaze, true colour, soft contact shadow, no props, no hands, "
    "no text."
)
ENTRY = FORMULA + "\n" + EXAMPLE


def entry_text():
    """Return the reusable template plus one shootable filled example."""
    return ENTRY


def main():
    """Write the formula to /output/entry.txt for the judge."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
