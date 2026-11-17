from datetime import datetime


class Worker:
    def __init__(self, name="", position="", salary=0, year_start=0):
        self.name = name
        self.position = position
        self.salary = salary
        self.year_start = year_start

    @classmethod
    def from_record(cls, name, position, salary, year_start):
        return cls(name, position, salary, year_start)

    @classmethod
    def minimal(cls, name, year_start):
        return cls(name, "Не назначена", 0, year_start)

    @classmethod
    def from_experience(cls, name, position, salary, experience):
        if not isinstance(experience, int) or experience < 0:
            raise ValueError("стаж должен быть целым неотрицательным числом")
        current_year = datetime.now().year
        year_start = current_year - experience
        if year_start < 1900 or year_start > current_year:
            raise ValueError(f"стаж не может приводить к году начала работы от 1900 до {current_year}")
        return cls(name, position, salary, year_start)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("name должен быть непустой строкой")
        self._name = value

    @property
    def position(self):
        return self._position

    @position.setter
    def position(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("position должен быть непустой строкой")
        self._position = value

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("salary должен быть неотрицательным числом")
        self._salary = value

    @property
    def year_start(self):
        return self._year_start

    @year_start.setter
    def year_start(self, value):
        current_year = datetime.now().year
        if not isinstance(value, int) or value < 1900 or value > current_year:
            raise ValueError(
                f"year_start должен быть числом от 1900 до {current_year}")
        self._year_start = value

    def update(self, position=None, salary=None, year_start=None):
        if position is not None:
            self.position = position
        if salary is not None:
            self.salary = salary
        if year_start is not None:
            self.year_start = year_start

    def display(self):
        return (f"Сотрудник: {self._name} | Должность: {self._position} | "
                f"Зарплата: {self._salary} руб. | Год начала работы: {self._year_start}")

    def get_lastname(self):
        return self._name.split()[0] if self._name else ""

    def get_experience(self, current_year):
        return current_year - self._year_start

    def __del__(self):
        print(f"\n__del__: уничтожаю объект Worker ({getattr(self, '_name', 'неизвестно')})")

    def __repr__(self):
        return self.display()