import os
import sys
from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    valid_exts = (".jpg", ".jpeg", ".png")
    in_ext = os.path.splitext(sys.argv[1])[1].lower()
    out_ext = os.path.splitext(sys.argv[2])[1].lower()

    if in_ext not in valid_exts:
        sys.exit("Invalid input")
    if out_ext not in valid_exts:
        sys.exit("Invalid output")
    if in_ext != out_ext:
        sys.exit("Input and output have different extensions")

    try:
        with Image.open("shirt.png") as shirt, Image.open(sys.argv[1]) as img:
            img = ImageOps.fit(img, shirt.size)
            img.paste(shirt, shirt)
            img.save(sys.argv[2])
    except FileNotFoundError:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    main()
