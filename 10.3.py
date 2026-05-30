from PIL import Image, ImageDraw, ImageFont
import random
holidays = {
    "8 марта": "8марта.jpg",
    "23 февраля": "23фев.jpg",
    "день рождение": "сдр.jpg",
    "новый год": "новыйгод.jpg",
    "масленица": "масленица.jpg"
}
a = input("К какому празднику нужна открытка?").strip()
i = input("Кого хотите поздравить?Введите имя: ")

if a in holidays:
    img = Image.open(holidays[a])
    draw = ImageDraw.Draw(img)
    text = f"{i}, поздравляю!"
    colors = ["red", "blue", "green", "purple", "orange"]

    fonts = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\times.ttf",
        r"C:\Windows\Fonts\comic.ttf"
    ]
    color = random.choice(colors)
    font = ImageFont.truetype(
        random.choice(fonts),
        50
    )
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]

    width, height = img.size
    x = (width - text_width) // 2
    y = 30

    draw.text((x, y), text, fill=color, font=font)
    img.show()
    img.save(f"{i}_открытка.png")
else:
    print("Для этого праздника открытка не найдена.")