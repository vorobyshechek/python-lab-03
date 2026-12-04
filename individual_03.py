if __name__ == "__main__":
    text = input("Введите последовательность букв с точкой: ")
    letter = input("Введите букву для вставки: ")
    index = text.find("и")

    if index == -1:
        print(f"Результат: {text}")
        print("Вставка невозможна")
    else:
        boundary = index + 1
        result = text[:boundary] + letter + text[boundary:]
        print(f"Результат: {result}")
