if __name__ == "__main__":
    text = input("Введите предложение: ")
    first_position = -1

    for index in range(len(text) - 1):
        if text[index:index + 2] in ("чу", "щу"):
            first_position = index
            break

    if first_position == -1:
        print("Нет")
    else:
        print("Да")
        print(f"Порядковый номер: {first_position + 1}")
