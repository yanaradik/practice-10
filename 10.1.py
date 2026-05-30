from PIL import Image
img = Image.open("открытка.jpg")
print(img.size)
cropped = img.crop((0, 0, 1300, 500))
cropped.save("croppedimg.jpg")