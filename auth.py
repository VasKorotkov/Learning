import os

def validate_login(login):
    if not login:
        print("Ошибка: Логин не может быть пустым!")
        return False

    if len(login) < 3:
        print("Ошибка: Логин должен быть не менее 3 символов!")
        return False

    if len(login) > 20:
        print("Ошибка: Логин должен быть не более 20 символов!")
        return False

    if ' ' in login:
        print("Ошибка: Логин не должен содержать пробелы!")
        return False

    return True


def validate_password(password):
    if not password:
        print("Ошибка: Пароль не может быть пустым!")
        return False

    if len(password) < 4:
        print("Ошибка: Пароль должен быть не менее 4 символов!")
        return False

    if len(password) > 32:
        print("Ошибка: Пароль должен быть не более 32 символов!")
        return False

    return True


def check_login_exists(login):
    if not os.path.exists("users.txt"):
        return False

    with open("users.txt", "r", encoding="utf-8") as file:
        for line in file:
            saved_login = line.strip().split(":")[0]
            if saved_login == login:
                return True

    return False


def save_user(login, password):
    with open("users.txt", "a", encoding="utf-8") as file:
        file.write(f"{login}:{password}\n")

    return True


def register():
    print("\n РЕГИСТРАЦИЯ")

    while True:
        login = input("Введите логин (от 3 до 20 символов): ")

        if not validate_login(login):
            continue

        if check_login_exists(login):
            print("Ошибка: Такой логин уже существует! Придумайте другой.")
            continue

        break

    while True:
        password = input("Введите пароль (от 4 до 32 символов): ")

        if not validate_password(password):
            continue

        password_confirm = input("Повторите пароль: ")
        if password != password_confirm:
            print("Ошибка: Пароли не совпадают!")
            continue

        break

    save_user(login, password)
    print(f"\nРегистрация прошла успешно! Добро пожаловать, {login}!")


def check_credentials(login, password):
    if not os.path.exists("users.txt"):
        return False

    with open("users.txt", "r", encoding="utf-8") as file:
        for line in file:
            saved_login, saved_password = line.strip().split(":")
            if saved_login == login and saved_password == password:
                return True

    return False


def login():
    print("\n АВТОРИЗАЦИЯ")

    login_input = input("Введите логин: ")

    if not login_input:
        print("Ошибка: Логин не может быть пустым!")
        return False

    password_input = input("Введите пароль: ")

    if not password_input:
        print("Ошибка: Пароль не может быть пустым!")
        return False

    if check_credentials(login_input, password_input):
        print(f"\nАвторизация успешна! Добро пожаловать, {login_input}!")
        return True
    else:
        print("\nОшибка авторизации: Неверный логин или пароль!")
        return False


def main():
    print("Привет, давай авторизуемся")

    while True:
        print("\nВыберите действие:")
        print("1 - Регистрация")
        print("2 - Авторизация")
        print("3 - Выход")

        choice = input("Ваш выбор (1/2/3): ")

        if choice == "1":
            register()

        elif choice == "2":
            success = login()
            if success:
                print("\n--- ОСНОВНОЕ МЕНЮ ---")
                print("Вы успешно вошли в систему!")
                print("Для выхода нажмите Enter...")
                input()
                continue

        elif choice == "3":
            print("\nДо свидания!")
            break

        else:
            print("Ошибка: Введите 1, 2 или 3.")


if __name__ == "__main__":
    main()