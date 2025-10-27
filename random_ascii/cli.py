"""CLI for random ASCII art generation."""

import sys
import random
from pyfiglet import Figlet


def main():
    """Generate random ASCII art for a given word."""
    if len(sys.argv) != 2:
        print("Usage: random-ascii <word>", file=sys.stderr)
        sys.exit(1)

    word = sys.argv[1]

    # Get all available fonts
    figlet = Figlet()
    fonts = figlet.getFonts()

    # Randomly select a font
    random_font = random.choice(fonts)

    # Generate ASCII art with the random font
    figlet.setFont(font=random_font)
    ascii_art = figlet.renderText(word)

    print(ascii_art)


if __name__ == "__main__":
    main()
