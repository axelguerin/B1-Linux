import argparse
from pathlib import Path
from PIL import Image, ImageOps

import math
from PIL import ImageDraw

parser = argparse.ArgumentParser(description="Creer un montage des images d'un dossier")
parser.add_argument("source")
parser.add_argument("destination")
args = parser.parse_args()
try:
    files = sorted(f for f in Path(args.source).iterdir()
                   if f.is_file() and f.suffix.lower() in {".png", ".jpg", ".jpeg"}
                   and f.resolve() != Path(args.destination).resolve())
    if not files:
        raise ValueError("Aucune image trouvee")
    columns = min(3, len(files))
    rows = math.ceil(len(files) / columns)
    width, height = 320, 260
    montage = Image.new("RGB", (columns * width, rows * height), "#20242b")
    draw = ImageDraw.Draw(montage)
    for i, file in enumerate(files):
        with Image.open(file) as source:
            image = ImageOps.contain(source.convert("RGB"), (300, 225))
        x, y = (i % columns) * width, (i // columns) * height
        montage.paste(image, (x + (width-image.width)//2, y + (230-image.height)//2))
        draw.text((x+10, y+235), file.name, fill="white")
    montage.save(args.destination)
except (OSError, ValueError) as error:
    parser.exit(1, f"Erreur : {error}\n")
