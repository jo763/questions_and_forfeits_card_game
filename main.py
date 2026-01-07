import pandas as pd
from PIL import Image, ImageDraw, ImageFont

df = pd.read_csv("questions.csv")
import os

CARD_WIDTH = 750
CARD_HEIGHT = 1050
MARGIN = 60
BG_COLOR = (245, 245, 240)
TEXT_COLOR = (30, 30, 30)

font = ImageFont.truetype("arial.ttf", 48)

def draw_wrapped_text(draw, text, font, x, y, max_width, line_spacing=10):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + (" " if current_line else "") + word
        width, _ = draw.textbbox((0, 0), test_line, font=font)[2:4]

        if width <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word

    lines.append(current_line)

    for line in lines:
        draw.text((x, y), line, font=font, fill=TEXT_COLOR)
        y += font.size + line_spacing


os.makedirs("cards", exist_ok=True)

for _, row in df.iterrows():
    img = Image.new("RGB", (CARD_WIDTH, CARD_HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    draw_wrapped_text(
        draw,
        row["Question"],
        font,
        MARGIN,
        MARGIN,
        CARD_WIDTH - 2 * MARGIN
    )

    img.save(f"cards/card_{row['ID']}.png")


