import os
from pathlib import Path

#НАСТРОЙКИ
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

#ТЕМЫ ОФОРМЛЕНИЯ
themes = {
    "1": ("Чёрный фон, белый текст", "0F"),
    "2": ("Белый фон, чёрный текст", "F0"),
    "3": ("Зелёный фон, чёрный текст", "20"),
    "4": ("Серый фон, белый текст", "8F"),
}

#СПРАВОЧНИК
catalog = {
    "1": {
        "name": "Раздел 1: Введение в эмбриологию",
        "chapters": {
            "1": "Эмбриология как наука",
            "2": "Роль половых клеток, их особенности",
            "3": "Строение сперматозоида",
            "4": "Строение яйцеклетки",
            "5": "Оогенез",
            "6": "Сперматогенез",
            "7": "Сравнительная характеристика сперматогенеза и оогенеза",
            "8": "Оплодотворение",
        }
    },
    "2": {
        "name": "Раздел 2: Эмбриональный этап эмбриогенеза",
        "chapters": {
            "1": "Дробление, бластула",
            "2": "Имплантация",
            "3": "Гаструляция",
            "4": "Производные зародышевых листков: эктодерма",
            "5": "Производные зародышевых листков: мезодерма",
            "6": "Производные зародышевых листков: энтодерма",
            "7": "Образование и дифференцировка мезенхимы",
        }
    },
    "3": {
        "name": "Раздел 3: Внезародышевые органы",
        "chapters": {
            "1": "Амнион",
            "2": "Желточный мешок",
            "3": "Хорион",
            "4": "Аллантоис",
        }
    },
    "4": {
        "name": "Раздел 4: Плодный этап эмбриогенеза",
        "chapters": {
            "1": "Пупочный канатик",
            "2": "Плацента",
            "3": "Гемато-плацентарный барьер",
            "4": "Функции плаценты",
            "5": "Особенности эмбриогенеза человека",
        }
    }
}


#УТИЛИТЫ
def pause(msg="Нажмите Enter, чтобы вернуться..."):
    input(msg)


def _read_text_with_fallback(file_path: Path) -> str:
    """Читает файл с попытками нескольких кодировок."""
    for enc in ("utf-8", "utf-8-sig", "cp1251"):
        try:
            return file_path.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
    return "Не удалось прочитать файл из-за кодировки. Попробуйте сохранить его в UTF-8."


def read_chapter(section_id: str, chapter_id: str, short: bool = False) -> str:
    """Читает текст главы (полный или краткий)."""
    suffix = "_short" if short else ""
    file_path = DATA_DIR / f"razdel{section_id}" / f"glava{chapter_id}{suffix}.txt"

    if not file_path.exists():
        return (
            "Файл не найден.\n"
            f"Ожидался путь: {file_path}\n"
            "Проверьте правильность структуры папок и имён файлов."
        )
    return _read_text_with_fallback(file_path)


#МЕНЮ ТЕМ
def choose_theme():
    os.system("cls")
    print("Выбор темы оформления:\n")
    for key, (desc, _) in themes.items():
        print(f"{key}. {desc}")
    print("0. Назад")
    choice = input("\nВведите номер: ").strip()
    if choice == "0":
        return
    elif choice in themes:
        os.system(f"color {themes[choice][1]}")
    else:
        print("Некорректный выбор.")
        pause()


#МЕНЮ ГЛАВ
def chapter_menu(section_id: str):
    section = catalog[section_id]
    while True:
        os.system("cls")
        print(f"\n=== {section['name']} ===")
        for chap_id, chap_name in section['chapters'].items():
            print(f"{chap_id}. {chap_name}")
        print("0. Назад")
        choice = input("Выберите главу: ").strip()
        if choice == "0":
            break
        elif choice in section['chapters']:
            title = section['chapters'][choice]
            print(f"\n--- {title} ---")
            print("1. Открыть полный текст")
            print("2. Открыть краткий пересказ")
            print("0. Назад")
            sub_choice = input("Ваш выбор: ").strip()
            if sub_choice == "0":
                break
            elif sub_choice == "1":
                print("\n" + "-" * 70)
                print(read_chapter(section_id, choice, short=False))
                print("-" * 70)
                pause()
            elif sub_choice == "2":
                print("\n" + "-" * 70)
                print(read_chapter(section_id, choice, short=True))
                print("-" * 70)
                pause()
            else:
                print("Некорректный выбор.")
                pause()
        else:
            print("Некорректный выбор.")
            pause()


#ТЕСТЫ
def run_test_for_section(section_choice):
    while True:  #цикл для повтора теста
        os.system("cls")

        file_path = DATA_DIR / f"razdel{section_choice}" / f"test_razdel{section_choice}.txt"

        print("Это тест по всем пройденным темам выбранного раздела.")
        print("В конце прохождения теста вы узнаете количество данных вами правильных ответов. Удачи!\n")

        print("1. Начать тест")
        print("2. Вернуться в главное меню")
        choice = input("\nВаш выбор: ").strip()

        if choice != "1":
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read().strip().split("\n\n")
        except UnicodeDecodeError:
            try:
                with open(file_path, "r", encoding="cp1251") as f:
                    content = f.read().strip().split("\n\n")
            except Exception as e:
                print(f"Ошибка при чтении файла: {e}")
                pause()
                return
        except FileNotFoundError:
            print("Файл с тестами не найден.")
            pause()
            return

        score = 0
        total = 0
        interrupted = False

        for block in content:
            lines = block.strip().split("\n")
            question = lines[0].replace("Вопрос: ", "")
            answers = lines[1:-1]
            correct = lines[-1].replace("Правильный ответ: ", "").strip().upper()

            print("\n" + question)
            for ans in answers:
                print(ans)
            print("Введите '0' для выхода из теста.")

            user_answer = input("Ваш ответ: ").strip().upper()

            if user_answer == "0":
                interrupted = True
                break  # прерываем тест и возвращаемся в меню

            if user_answer == correct:
                print("Верно!")
                score += 1
            else:
                print(f"Неверно. Правильный ответ: {correct}")
            total += 1

        if interrupted:
            print("\nТест был прерван.")
            pause()
            return  # сразу назад в меню

        print(f"\nВаш результат: {score} правильных из {total} вопросов.")

        print("\n1. Повторить тест")
        print("2. Вернуться в главное меню")
        post_choice = input("\nВаш выбор: ").strip()
        if post_choice != "1":
            break



def run_final_test():
    while True:  #цикл для повтора итогового теста
        os.system("cls")

        file_path = DATA_DIR / "final_test.txt"

        print("Это итоговый тест по всем разделам. Он состоит из 150 вопросов.")
        print("В конце прохождения теста вы узнаете количество данных вами правильных ответов. Удачи!\n")

        print("1. Начать итоговый тест")
        print("2. Вернуться в главное меню")
        choice = input("\nВаш выбор: ").strip()

        if choice != "1":
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read().strip().split("\n\n")
        except UnicodeDecodeError:
            try:
                with open(file_path, "r", encoding="cp1251") as f:
                    content = f.read().strip().split("\n\n")
            except Exception as e:
                print(f"Ошибка при чтении файла: {e}")
                pause()
                return
        except FileNotFoundError:
            print("Файл с итоговым тестом не найден.")
            pause()
            return

        score = 0
        total = 0
        interrupted = False

        for block in content:
            lines = block.strip().split("\n")
            question = lines[0].replace("Вопрос: ", "")
            answers = lines[1:-1]
            correct = lines[-1].replace("Правильный ответ: ", "").strip().upper()

            print("\n" + question)
            for ans in answers:
                print(ans)
            print("Введите '0' для выхода из теста.")

            user_answer = input("Ваш ответ: ").strip().upper()

            if user_answer == "0":
                interrupted = True
                break

            if user_answer == correct:
                print("Верно!")
                score += 1
            else:
                print(f"Неверно. Правильный ответ: {correct}")
            total += 1

        if interrupted:
            print("\nТест был прерван.")
            pause()
            return

        print(f"\nВаш результат: {score} правильных из {total} вопросов.")

        print("\n1. Повторить тест")
        print("2. Вернуться в главное меню")
        post_choice = input("\nВаш выбор: ").strip()
        if post_choice != "1":
            break



#ГЛАВНОЕ МЕНЮ
def main_menu():
    os.system("cls")
    while True:
        os.system("cls")
        print("Справочник по эмбриональному развитию человека")
        print("1. Открыть содержание справочника")
        print("2. Пройти проверочные тесты")
        print("3. Выбрать тему оформления")
        print("0. Выход")

        choice = input("\nВаш выбор: ").strip()
        if choice == "0":
            break
        elif choice == "1":
            content_menu()  # Перейти к содержанию справочника
        elif choice == "2":
            test_menu()  # Пройти тесты
        elif choice == "3":
            choose_theme()  # Выбор темы оформления
        else:
            print("Некорректный выбор.")
            pause()


def content_menu():
    os.system("cls")
    print("Выберите раздел:\n")
    for sec_id, sec in catalog.items():
        print(f"{sec_id}. {sec['name']}")
    print("0. Назад")
    choice = input("\nВыберите раздел: ").strip()
    if choice == "0":
        return
    elif choice in catalog:
        chapter_menu(choice)  # Переход к главам выбранного раздела
    else:
        print("Некорректный выбор.")
        pause()


def test_menu():
    os.system("cls")
    print("Выберите раздел для прохождения тестов:")
    for sec_id, sec in catalog.items():
        print(f"{sec_id}. {sec['name']}")
    print("5. Итоговый тест по всем разделам")
    print("0. Назад")
    choice = input("\nВаш выбор: ").strip()
    if choice == "0":
        return
    elif choice in catalog:
        run_test_for_section(choice)  # Пройти тест по выбранному разделу
    elif choice == "5":
        run_final_test()  # Пройти итоговый тест
    else:
        print("Некорректный выбор.")
        pause()


if __name__ == "__main__":
    os.system(f"color {themes['2'][1]}")
    main_menu()
