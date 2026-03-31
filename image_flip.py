"""
Detailed explanation of this script

Goal:
- Flip an image horizontally (left-to-right) using Pillow.

Line-by-line flow:
1) Import Image class from PIL.
2) Open input image image_dog.jpg.
3) Create horizontally flipped image with FLIP_LEFT_RIGHT transpose operation.
4) Save output as flip_horaizontaly.jpg.
5) Show original image.
6) Show flipped image.

Input:
- Requires image_dog.jpg in current directory.

Output:
- New file: flip_horaizontaly.jpg.
- Two display windows (original and flipped image).
"""

from PIL import Image

image = Image.open("image_dog.jpg")
flip = image.transpose(Image.FLIP_LEFT_RIGHT)
flip.save('flip_horaizontaly.jpg')
image.show()
flip.show()