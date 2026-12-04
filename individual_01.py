if __name__ == "__main__":
    text = input("Введите предложение: ")
    selected = text[2::3]

    if selected:
        for char in selected:
            print(char)
    else:
        print("Не найдено")
