from PIL import Image

image = Image.open("image_dog.jpg")
flip = image.transpose(Image.FLIP_LEFT_RIGHT)
flip.save('flip_horaizontaly.jpg')
image.show()
flip.show()