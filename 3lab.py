from PIL import Image


# Чтение координат из файла
def read_keys(filename):
    coords = []

    try:
        f = open(filename, "r")
        lines = f.readlines()
        f.close()
    except:
        print("Ошибка открытия файла ключей")
        return coords

    for line in lines:
        nums = []
        temp = ""

        for ch in line:
            if ch.isdigit():
                temp += ch
            else:
                if temp != "":
                    nums.append(int(temp))
                    temp = ""

        if temp != "":
            nums.append(int(temp))

        if len(nums) >= 2:
            coords.append((nums[0], nums[1]))

    return coords


# Текст в биты
def text_to_bits(text):
    bits = []
    data = text.encode("utf-8")

    for byte in data:
        b = format(byte, "08b")
        for i in b:
            bits.append(int(i))

    return bits


# Биты в текст
def bits_to_text(bits):
    res = []
    i = 0

    while i + 7 < len(bits):
        part = bits[i:i + 8]

        s = ""
        for b in part:
            s += str(b)

        num = int(s, 2)

        if num == 0:
            break

        res.append(num)
        i += 8

    try:
        return bytes(res).decode("utf-8", errors="ignore")
    except:
        return ""


# Замена младшего бита
def change_bit(value, bit):
    return (value & 254) | bit


# Задание 1
def task1_decode():
    
    print("При пустом вводе, автоматически будет выбран new30.png")
    img_name = input("Имя изображения: " )
    print("При пустом вводе, автоматически будет выбран keys30.txt")
    key_name = input("Имя файла ключей: " )

    if img_name == "":
        img_name = "new30.png"
    if key_name == "":
        key_name = "keys30.txt"

    coords = read_keys(key_name)

    if not coords:
        return

    try:
        img = Image.open(img_name).convert("RGB")
    except:
        print("Ошибка открытия изображения")
        return

    w, h = img.size
    px = img.load()

    bytes_list = []

    # Читаем синий канал
    for x, y in coords:
        if 0 <= x < w and 0 <= y < h:
            r, g, b = px[x, y]
            bytes_list.append(b)

    try:
        text = bytes(bytes_list).decode("utf-8", errors="ignore")
    except:
        text = ""

    print("\nРезультат:")
    print(text)


# Задание 1.2 - Кодирование
def task2_encode():

    img_name = input("Исходное изображение: ")
    out_name = input("Новое изображение: ")
    print("При пустом вводе, автоматически будет выбран keys30.txt")
    key_name = input("Файл ключей: ")
    text = input("Текст: ")

    if key_name == "":
        key_name = "keys30.txt"

    coords = read_keys(key_name)

    if not coords:
        return

    try:
        img = Image.open(img_name).convert("RGB")
    except:
        print("Ошибка открытия изображения")
        return

    px = img.load()
    w, h = img.size

    bits = text_to_bits(text + "\0")

    if len(bits) > len(coords) * 3:
        print("Текст слишком длинный")
        return

    # Вывод первого символа
    if text != "":
        print("Первый символ:", text[0])
        print("Биты:", format(text.encode()[0], "08b"))

    i = 0
    shown = 0

    # Запись в R, G, B
    for x, y in coords:
        if i >= len(bits):
            break

        if 0 <= x < w and 0 <= y < h:
            r, g, b = px[x, y]
            old = (r, g, b)

            if i < len(bits):
                r = change_bit(r, bits[i])
                i += 1
            if i < len(bits):
                g = change_bit(g, bits[i])
                i += 1
            if i < len(bits):
                b = change_bit(b, bits[i])
                i += 1

            px[x, y] = (r, g, b)

            if shown < 3:
                print("\nПиксель:", (x, y))
                print("Было:", old)
                print("Стало:", (r, g, b))
                shown += 1

    try:
        img.save(out_name)
        print("\nСохранено как:", out_name)
    except:
        print("Ошибка сохранения")


# Задание 1.2 - Декодирование
def task3_decode():

    img_name = input("Изображение, которое нужно декодировать в текст: ")
    print("При пустом вводе, автоматически будет выбран keys30.txt")
    key_name = input("Файл ключей: ")

    if key_name == "":
        key_name = "keys30.txt"

    coords = read_keys(key_name)

    if not coords:
        return

    try:
        img = Image.open(img_name).convert("RGB")
    except:
        print("Ошибка открытия изображения")
        return

    px = img.load()
    w, h = img.size

    bits = []

    # Читаем младшие биты R, G, B
    for x, y in coords:
        if 0 <= x < w and 0 <= y < h:
            r, g, b = px[x, y]
            bits.append(r & 1)
            bits.append(g & 1)
            bits.append(b & 1)

    text = bits_to_text(bits)

    print("\nРезультат:")
    print(text)


# Меню
while True:
    print()
    print("1) Декодирование текста сообщения из задания #1")
    print("2) Кодирование изображения текстом по заданию #1.2")
    print("3) Декодирование изображения текстом по заданию #1.2")
    print("0) Выход")

    choice = input("Выбор: ")

    if choice == "1":
        task1_decode()
    elif choice == "2":
        task2_encode()
    elif choice == "3":
        task3_decode()
    elif choice == "0":
        print("Выход...")
        break
    else:
        print("Ошибка ввода")
