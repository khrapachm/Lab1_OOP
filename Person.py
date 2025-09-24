from abc import ABC, abstractmethod
from datetime import datetime

class ISing(ABC):
    @abstractmethod
    def sing(self):
        pass

class Person:
    def __init__(self, last_name, first_name, birth_date):
        self.last_name = last_name
        self.first_name = first_name
        self.birth_date = datetime.strptime(birth_date, "%d-%m-%Y")

class Student(ISing, Person):
    def __init__(self, last_name, first_name, course, student_card, birth_date):
        super().__init__(last_name, first_name, birth_date)
        self.course = course
        self.student_card = student_card

    def sing(self):
        print(f"Студент {self.first_name} {self.last_name} співає!")

    def save_to_dict(self):
        return {
            "Прізвище": self.last_name,
            "Ім'я": self.first_name,
            "Курс": self.course,
            "Студентський квиток": self.student_card,
            "Дата народження": self.birth_date.strftime("%d-%m-%Y")
        }

    @staticmethod
    def extract_from_dict(data: dict):
        return Student(
            data["Прізвище"],
            data["Ім'я"],
            int(data["Курс"]),
            data["Студентський квиток"],
            data["Дата народження"]
        )

class Teacher(ISing, Person):
    def __init__(self, last_name, first_name, birth_date):
        super().__init__(last_name, first_name, birth_date)

    def sing(self):
        print(f"Вчитель {self.last_name} співає!")


class Astronaut(ISing, Person):
    def __init__(self, last_name, first_name, birth_date):
        super().__init__(last_name, first_name, birth_date)

    def sing(self):
        print(f"Астронавт {self.last_name} співає у космосі!")