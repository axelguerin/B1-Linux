import argparse
from pathlib import Path
from PIL import Image, ImageOps

parser = argparse.ArgumentParser(description="rotate")
parser.add_argument("source")
parser.add_argument("destination")
parser.add_argument("angle", type=float, help="Angle en degres, sens antihoraire")
args = parser.parse_args()
try:
    with Image.open(args.source) as source:
        image = source.convert("RGB")
        result = image.rotate(args.angle, expand=True)
        result.save(args.destination)
except (OSError, ValueError) as error:
    parser.exit(1, f"Erreur : {error}\n")
