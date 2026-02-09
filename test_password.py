MIN_LENGTH = 12


def main():
    user_password = input("Введите пароль: ")
    print(user_password)
    print(len(user_password))
    long_pass = is_very_long(user_password)
    digits = has_digits(user_password)
    lower_letters = has_lower_letters(user_password)
    upper_letters = has_upper_letters(user_password)
    symbols = has_symbols(user_password)
    score = rating_password(user_password)
    print(f"Длина пароля: {'Достаточная' if long_pass else 'Недостаточная'}")
    print(f"Наличие цифр в пароле: {'Есть' if digits else 'Нет'}")
    print(f"Наличие строчных букв {'Есть' if lower_letters else 'Нет'}")
    print(f"Наличие заглавных букв {'Есть' if upper_letters else 'Нет'}")
    print(f"Наличие спец символов {'Есть' if symbols else 'Нет'}")
    print(f"Рейтинг пароля: {rating_password(user_password)}'/10'")
    print(
        'Слабый пароль' if score < 4 else 'Нормальный пароль'
        if score < 6 else 'Надежный пароль'
    )


def rating_password(password):
    score = 0
    check_func = [
        is_very_long,
        has_digits,
        has_lower_letters,
        has_upper_letters,
        has_symbols
    ]
    for func in check_func:
        if func(password):
            score += 2
    return score


def is_very_long(password):
    return len(password) >= MIN_LENGTH


def has_digits(password):
    return any(char.isdigit() for char in password)


def has_lower_letters(password):
    return any(char.islower() for char in password)


def has_upper_letters(password):
    return any(char.isupper() for char in password)


def has_symbols(password):
    return any(
        not char.isdigit() and not char.isalpha()
        and not char.isspace() for char in password
    )


if __name__ == '__main__':
    main()
