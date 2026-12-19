class Contact:
    def __init__(self, name: str, phone: str):
        self.name = name
        self.phone = phone


class ContactBook:
    def __init__(self):
        # Словарь: {имя: объект Contact}
        self.contacts: dict[str, Contact] = {}

    @staticmethod
    def _box(lines: list[str], title: str = "") -> str:
        content_width = max([len(line) for line in lines] + [len(title)] + [10])
        width = content_width + 2

        if title:
            header = f" {title} ".center(width, "─")
            top = f"┌{header}┐"
        else:
            top = f"┌{'─' * width}┐"

        body = [f"│ {line.ljust(content_width)} │" for line in lines]
        bottom = f"└{'─' * width}┘"
        return "\n".join([top, *body, bottom])

    def show_box(self, lines: list[str], title: str = ""):
        print("\n" + self._box(lines, title))

    def add_contact(self, name: str, phone: str):
        self.contacts[name] = Contact(name, phone)
        self.show_box([f"Контакт '{name}' добавлен."], "Успешно")

    def show_all(self):
        if not self.contacts:
            self.show_box(["Список контактов пуст."], "Список контактов")
            return

        lines = [f"{c.name}: {c.phone}" for c in self.contacts.values()]
        self.show_box(lines, "Список контактов")

    def find_contact(self, name: str):
        if name in self.contacts:
            c = self.contacts[name]
            self.show_box([f"Контакт '{c.name}': {c.phone}"], "Результат поиска")
        else:
            self.show_box([f"Контакт '{name}' не найден"], "Поиск")

    def update_contact(self, name: str, new_phone: str):
        if name in self.contacts:
            self.contacts[name].phone = new_phone
            self.show_box(
                [f"Контакт '{name}' изменен на номер {new_phone}"],
                "Обновлено",
            )
        else:
            self.show_box([f"Контакт '{name}' не найден"], "Ошибка")

    def delete_contact(self, name: str):
        if name in self.contacts:
            del self.contacts[name]
            self.show_box([f"Контакт '{name}' удален"], "Удалено")
        else:
            self.show_box([f"Контакт '{name}' не найден"], "Ошибка")


def main():
    book = ContactBook()
    menu_lines = [
        "1. Добавить контакт",
        "2. Посмотреть все контакты",
        "3. Найти контакт",
        "4. Изменить контакт",
        "5. Удалить контакт",
        "6. Выход",
    ]

    while True:
        book.show_box(menu_lines, "Меню")
        choice = input("Выберите действие (1-6): ").strip()

        if choice == "1":
            name = input("Имя: ").strip()
            phone = input("Номер телефона: ").strip()
            book.add_contact(name, phone)

        elif choice == "2":
            book.show_all()

        elif choice == "3":
            name = input("Имя для поиска: ").strip()
            book.find_contact(name)

        elif choice == "4":
            name = input("Имя контакта для изменения: ").strip()
            if name in book.contacts:
                new_phone = input("Новый номер телефона: ").strip()
                book.update_contact(name, new_phone)
            else:
                book.update_contact(name, "")

        elif choice == "5":
            name = input("Имя для удаления: ").strip()
            book.delete_contact(name)

        elif choice == "6":
            book.show_box(["Выход из программы."], "Пока")
            break

        else:
            book.show_box(["Введите число от 1 до 6."], "Неверный ввод")


if __name__ == "__main__":
    main()
    # Изменения для тестовой ветки
