import json
import Person
from datetime import datetime
import re

OPTIONS = ["Ім'я:", "Прізвище:", "Курс:", "Номер квитка:", "Дата народженя:"]

class Database:
    FILE = "database.txt"

    @staticmethod
    def save_object(obj_type: str, name: str, data: dict):
        with open(Database.FILE, "a", encoding="utf-8") as f:
            f.write(f"{obj_type} {name}\n")
            f.write(json.dumps(data, ensure_ascii=False, indent=4))
            f.write(";\n")

    @staticmethod
    def load_students():
        students = []
        if not open(Database.FILE, encoding="utf-8"):
            return students

        with open(Database.FILE, encoding="utf-8") as f:
            lines = f.read().split(";\n")
            for block in lines:
                block = block.strip()
                if not block:
                    continue
                header, json_part = block.split("\n", 1)
                obj_type, _ = header.split(" ", 1)
                if obj_type == "Student":
                    data = json.loads(json_part)
                    students.append(Person.Student.extract_from_dict(data))
        return students

def summer_birth(student: Person.Student):
    return student.birth_date.month in (6, 7, 8)

def check_date_format(date_str: str) -> bool:
    try:
        datetime.strptime(date_str, "%d-%m-%Y")
        return True
    except ValueError:
        return False

def check_digit_format(text: str) -> bool:
    return text.isdigit()

def check_string_format(text: str) -> bool:
    pattern = r'^[A-Za-zА-Яа-яЇїІіЄєҐґ\s]+$'
    return bool(re.match(pattern, text))

def main():
    user_input = input("\nОберіть дію:\n1 - Додати студента\n2 - Переглянути список студентів\n")
    match(user_input):
        case "1":
           while True:
               first_name = input("Ім'я:")
               if not check_string_format(first_name):
                print("Невірний формат!")
                break
    
               last_name = input("Прізвище:")
               if not check_string_format(last_name):
                print("Невірний формат!")
                break

               course = input("Курс:")
               if not check_digit_format(course):
                print("Невірний формат!")
                break
               
               student_card = input("Номер квитка:")
               if not check_digit_format(student_card):
                print("Невірний формат!")
                break

               birth_date = input("Дата народження:")
               if check_date_format(birth_date) == False:
                print("Невірний формат!")
                break
               
               new_student = Person.Student(first_name, last_name, course, student_card, birth_date)
               Database.save_object("Student", new_student.last_name, new_student.save_to_dict())
               break
        case "2":
           all_students = Database.load_students() 
           students_born_in_summer = [st for st in all_students if st.course == 3 and summer_birth(st)]
           print(f"Cтуденти 3-го курсу, які народилися влітку:")
           for st in students_born_in_summer:
               print(f"{st.last_name} {st.first_name}, {st.course} курс, {st.birth_date.strftime('%d-%m-%Y')}, ID квитка: {st.student_card} ")
           print(f"\nКількість студентів: {len(students_born_in_summer)}")
        case _:
            print("Невідома команда.")
            
if __name__ == "__main__":
    while True:
        main()
