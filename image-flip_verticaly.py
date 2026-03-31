"""
Detailed explanation of this script

Goal:
- Flip an image vertically (top-to-bottom) using Pillow.

Line-by-line flow:
1) Import Image class from PIL.
2) Open local image file image_dog.jpg.
3) Create vertically flipped image with FLIP_TOP_BOTTOM transpose operation.
4) Save flipped image as flip_Verticaly.jpg.
5) Display the flipped image window.

Input:
- Input file required: image_dog.jpg in the same folder.

Output:
- Saved output file: flip_Verticaly.jpg.
- On-screen preview of flipped image.
"""

from PIL import Image

image = Image.open("image_dog.jpg")
flip = image.transpose(Image.FLIP_TOP_BOTTOM)
flip.save('flip_Verticaly.jpg')
flip.show()