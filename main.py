from datetime import datetime
from worker import Worker


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Введите число больше нуля.")
                continue
            return value
        except ValueError:
            print("Введите целое число.")


def input_worker(number, workers_list):
    print(f"\n--- Ввод данных сотрудника #{number} ---")
    while True:
        name = input("Фамилия и инициалы: ")
        position = input("Должность: ")
        salary = get_positive_int("Зарплата (руб.): ")
        year_start = get_positive_int("Год поступления на работу: ")
        candidate = Worker.from_record(name, position, salary, year_start)
        if any(w.get_lastname() == candidate.get_lastname() for w in workers_list):
            print("Такой сотрудник уже есть. Повторите ввод.")
            continue
        return candidate


def main():
    current_year = datetime.now().year

    print("=" * 50)
    print("  ООО «НТЕХ ЛАБ» — Управление персоналом")
    print("  Кейс-задача №3: WORKER")
    print("=" * 50)

    workers_list = []

    n = get_positive_int("\nКоличество сотрудников для ввода: ")
    for i in range(n):
        worker = input_worker(i + 1, workers_list)
        workers_list.append(worker)

    print("\n--- Все сотрудники ---")
    for w in workers_list:
        print(w.display())

    experience_threshold = get_positive_int("\nВведите значение стажа (лет) для поиска: ")

    print(f"\n--- Сотрудники со стажем больше {experience_threshold} лет ---")
    found = False
    for w in workers_list:
        experience = w.get_experience(current_year)
        if experience > experience_threshold:
            print(f"  {w.get_lastname()} — стаж: {experience} лет.")
            found = True

    if not found:
        print(f"  Сотрудников со стажем больше {experience_threshold} лет не найдено.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nВыход из программы.")