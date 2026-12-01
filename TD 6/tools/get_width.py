import argparse
from pathlib import Path
from PIL import Image, ImageOps

parser = argparse.ArgumentParser(description="Afficher la largeur en pixels")
parser.add_argument("source")
args = parser.parse_args()
try:
    with Image.open(args.source) as image:
        print(image.width)
except (OSError, ValueError) as error:
    parser.exit(1, f"Erreur : {error}\n")
