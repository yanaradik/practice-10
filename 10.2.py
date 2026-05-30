from PIL import Image
holidays = {
    "8 марта": "8марта.jpg",
    "23 февраля": "23фев.jpg",
    "день рождение": "сдр.jpg",
    "новый год": "новыйгод.jpg",
    "масленица": "масленица.jpg"
}
a = input("К какому празднику нужна открытка?").strip()

if a in holidays:
    img = Image.open(holidays[a])
    img.show()
else:
    print("Для этого праздника открытка не найдена.")