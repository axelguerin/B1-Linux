Mini-TP : outils Python
Installation sous Ubuntu : sudo apt install python3-pil
Ou dans un environnement virtuel : pip install -r requirements.txt

Depuis la racine du projet (les dossiers de destination doivent exister) :
python3 tools/grayscale.py images/image1.png output/gray.png
python3 tools/rotate.py images/image1.png output/rotate.png 90
python3 tools/pixelate.py images/image1.png output/pixel.png 15
python3 tools/get_width.py images/image1.png
python3 tools/montage.py processed output/montage.png

get_width affiche uniquement la largeur sur stdout.
Chaque outil accepte --help. Code retour 0 : succes ; non nul : erreur.
Les images originales restent intactes si la destination est differente.
