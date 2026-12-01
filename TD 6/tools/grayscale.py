import argparse
from pathlib import Path
from PIL import Image, ImageOps

parser = argparse.ArgumentParser(description="grayscale")
parser.add_argument("source")
parser.add_argument("destination")
args = parser.parse_args()
try:
    with Image.open(args.source) as source:
        image = source.convert("RGB")
        result = ImageOps.grayscale(image)
        result.save(args.destination)
except (OSError, ValueError) as error:
    parser.exit(1, f"Erreur : {error}\n")
