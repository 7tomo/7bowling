def bowling_score(rolls):
    """Подсчёт очков в боулинге по списку бросков."""
    # Преобразуем символы в числовые значения
    scores = []
    for i, roll in enumerate(rolls):
        if roll == "X":  # strike
            scores.append(10)
        elif roll == "/":  # spare
            scores.append(10 - scores[-1])
        elif roll == "F":  # foul
            scores.append(0)
        else:  # число
            scores.append(int(roll))

    total = 0
    frame = 0
    i = 0

    # Основной цикл по 10 фреймам
    while frame < 10:
        # Strike
        if rolls[i] == "X":
            total += 10 + scores[i + 1] + scores[i + 2]
            i += 1
        # Spare
        elif rolls[i + 1] == "/":
            total += 10 + scores[i + 2]
            i += 2
        # Обычный фрейм
        else:
            total += scores[i] + scores[i + 1]
            i += 2

        frame += 1

    return total


def main():
    print("🎳 Подсчёт очков в боулинге\n")
    mode = input("Введите '1' для ручного ввода бросков или '2' для примеров: ").strip()

    if mode == "1":
        rolls_str = input("Введите последовательность бросков (через пробел, например: X 7 / 9 0 X 0 8 8 / F 6 X X X 8 1):\n> ")
        rolls = rolls_str.split()
        print(f"Счёт: {bowling_score(rolls)}")

    else:
        print("\nПримеры игр:\n")
        games = {
            "Идеальная игра": ["X"] * 12,
            "Все спэа с 5 первым броском": ["5", "/"] * 10 + ["5"],
            "Без страйков и спэа": ["9", "0"] * 10,
            "Сложная игра": ["X", "7", "/", "9", "0", "X", "0", "8", "8", "/", "F", "6", "X", "X", "X", "8", "1"],
        }
        for name, rolls in games.items():
            print(f"{name:25s}: {bowling_score(rolls)} очков")


if __name__ == "__main__":
    main()
