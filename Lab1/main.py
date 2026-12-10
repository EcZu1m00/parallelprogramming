import argparse
import re

def read_file(filename: str) -> str:
    """Считывает содержимое исходного файла."""
    
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()

def is_valid_phone(phone: str) -> bool:
    """Проверяет правильность формата номера телефона."""
    
    pattern = (
        r"^(?:8|\+7)\s*\(?\d{3}\)?"
        r"[\s-]*\d{3}[\s-]*\d{2}[\s-]*\d{2}$"
    )

    return re.fullmatch(pattern, phone.strip()) is not None

def is_phone_contact(contact: str) -> bool:
    """Определяет, похож ли контакт на номер телефона."""
    
    return re.fullmatch(r"[+]?\d[\d\s().-]{8,}", contact.strip()) is not None

def process_ankets(text: str) -> tuple[list[str], list[str]]:
    """Разделяет анкеты на правильные и неправильные."""
    
    ankets = re.split(r"\n\s*\n", text.strip())

    valid_ankets = []
    invalid_ankets = []

    for anket in ankets:
        phone_match = re.search(
            r"Номер телефона или email:\s*(.+)",anket
        )

        if phone_match is None:
            valid_ankets.append(anket)
            continue

        contact = phone_match.group(1).strip()

        if not is_phone_contact(contact):
            valid_ankets.append(anket)
        elif is_valid_phone(contact):
            valid_ankets.append(anket)
        else:
            invalid_ankets.append(anket)

    return valid_ankets, invalid_ankets


def write_file(filename: str, ankets: list[str]) -> None:
    """Записывает правильные анкеты в выходной файл."""
    
    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n\n".join(ankets))

        if ankets:
            file.write("\n")


def main() -> None:
    """Главная функция программы."""
   
    parser = argparse.ArgumentParser(description="Проверка номеров телефонов в анкетах")

    parser.add_argument("filename", type=str, help="имя исходного файла")

    args = parser.parse_args()

    try:
        text = read_file(args.filename)

        valid_ankets, invalid_ankets = process_ankets(text)

        print("Анкеты с некорректными номерами телефонов:\n")

        if invalid_ankets:
            for anket in invalid_ankets:
                print(anket)
                print()
        else:
            print("Таких анкет нет.")

        print()
        print("Количество неправильных анкет:", len(invalid_ankets))

        write_file("result.txt", valid_ankets)

        print("\nРезультат сохранён в result.txt")

    except FileNotFoundError:
        print(f"Ошибка: файл '{args.filename}' не найден.")

    except PermissionError:
        print("Ошибка: недостаточно прав для работы с файлом.")

    except UnicodeDecodeError:
        print("Ошибка: неправильная кодировка файла.")

    except OSError as error:
        print(f"Ошибка при работе с файлом: {error}")


if __name__ == "__main__":
    main()
