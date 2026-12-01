import argparse
from pathlib import Path
from PIL import Image, ImageOps

parser = argparse.ArgumentParser(description="pixelate")
parser.add_argument("source")
parser.add_argument("destination")
parser.add_argument("size", type=int, help="Taille des pixels")
args = parser.parse_args()
if args.size <= 0:
    parser.error("La taille doit etre positive.")
try:
    with Image.open(args.source) as source:
        image = source.convert("RGB")
        result = image.resize((max(1, image.width // args.size), max(1, image.height // args.size)), Image.Resampling.BOX).resize(image.size, Image.Resampling.NEAREST)
        result.save(args.destination)
except (OSError, ValueError) as error:
    parser.exit(1, f"Erreur : {error}\n")
