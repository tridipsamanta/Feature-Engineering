from PIL import Image

image = Image.open("image_dog.jpg")
flip = image.transpose(Image.FLIP_TOP_BOTTOM)
flip.save('flip_Verticaly.jpg')
flip.show()