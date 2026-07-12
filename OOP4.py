class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'
        if course not in lecturer.courses_attached:
            return 'Ошибка'
        if course not in self.courses_in_progress:
            return 'Ошибка'

        lecturer.grades.setdefault(course, []).append(grade)
        return None

    @staticmethod
    def _average_grade(grades_dict):
        all_grades = [g for grades in grades_dict.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0.0

    def __str__(self):
        avg = self._average_grade(self.grades)
        courses_in_progress_str = ', '.join(self.courses_in_progress) or 'Нет'
        finished_courses_str = ', '.join(self.finished_courses) or 'Нет'
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade(self.grades) < self._average_grade(other.grades)

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade(self.grades) == self._average_grade(other.grades)


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.grades = {}

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            student.grades.setdefault(course, []).append(grade)
            return None
        else:
            return 'Ошибка'


class Lecturer(Mentor):
    @staticmethod
    def _average_grade(grades_dict):
        all_grades = [g for grades in grades_dict.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0.0

    def __str__(self):
        avg = self._average_grade(self.grades)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg:.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade(self.grades) < self._average_grade(other.grades)

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade(self.grades) == self._average_grade(other.grades)


class Reviewer(Mentor):
    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


# --- Функции для подсчёта средних оценок по курсу ---

def average_student_grade_by_course(students, course):
    """Средняя оценка за ДЗ по всем студентам в рамках конкретного курса."""
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
    return sum(total_grades) / len(total_grades) if total_grades else 0.0


def average_lecturer_grade_by_course(lecturers, course):
    """Средняя оценка за лекции всех лекторов в рамках курса."""
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            total_grades.extend(lecturer.grades[course])
    return sum(total_grades) / len(total_grades) if total_grades else 0.0


# --- Полевые испытания: создание экземпляров и проверка методов ---

# Студенты
student_1 = Student('Анна', 'Петрова', 'ж')
student_2 = Student('Борис', 'Иванов', 'м')

student_1.courses_in_progress.append('Python')
student_1.finished_courses.append('Git')
student_2.courses_in_progress.extend(['Python', 'SQL'])
student_2.finished_courses.append('HTML/CSS')

# Лекторы
lecturer_1 = Lecturer('Сергей', 'Смирнов')
lecturer_2 = Lecturer('Елена', 'Кузнецова')

lecturer_1.courses_attached.append('Python')
lecturer_2.courses_attached.extend(['Python', 'SQL'])

# Рецензенты (Reviewer)
reviewer_1 = Reviewer('Ольга', 'Соколова')
reviewer_2 = Reviewer('Дмитрий', 'Попов')

reviewer_1.courses_attached.append('Python')
reviewer_2.courses_attached.extend(['Python', 'SQL'])

# Выставляем оценки за ДЗ (через Reviewer)
reviewer_1.rate_hw(student_1, 'Python', 9)
reviewer_1.rate_hw(student_1, 'Python', 8)
reviewer_2.rate_hw(student_2, 'Python', 7)
reviewer_2.rate_hw(student_2, 'SQL', 10)

# Студенты ставят оценки лекторам за лекции
student_1.rate_lecture(lecturer_1, 'Python', 8)
student_1.rate_lecture(lecturer_2, 'Python', 9)
student_2.rate_lecture(lecturer_1, 'Python', 7)
student_2.rate_lecture(lecturer_2, 'SQL', 10)

# Проверка __str__
print('--- Студент 1 ---')
print(student_1)
print('\n--- Студент 2 ---')
print(student_2)
print('\n--- Лектор 1 ---')
print(lecturer_1)
print('\n--- Лектор 2 ---')
print(lecturer_2)
print('\n--- Рецензент 1 ---')
print(reviewer_1)
print('\n--- Рецензент 2 ---')
print(reviewer_2)

# Проверка сравнения студентов
print('\n--- Сравнение студентов ---')
if student_1 < student_2:
    print(f'{student_1.name} {student_1.surname} имеет меньшую среднюю оценку, чем {student_2.name} {student_2.surname}')
elif student_1 > student_2:
    print(f'{student_1.name} {student_1.surname} имеет большую среднюю оценку, чем {student_2.name} {student_2.surname}')
else:
    print('Средние оценки студентов равны.')

# Подсчёт средних оценок по курсам
print('\n--- Средние оценки по курсам ---')
students_list = [student_1, student_2]
lecturers_list = [lecturer_1, lecturer_2]

avg_python_students = average_student_grade_by_course(students_list, 'Python')
avg_sql_students = average_student_grade_by_course(students_list, 'SQL')
avg_python_lecturers = average_lecturer_grade_by_course(lecturers_list, 'Python')
avg_sql_lecturers = average_lecturer_grade_by_course(lecturers_list, 'SQL')

print(f'Средняя оценка студентов по Python: {avg_python_students:.1f}')
print(f'Средняя оценка студентов по SQL: {avg_sql_students:.1f}')
print(f'Средняя оценка лекторов по Python: {avg_python_lecturers:.1f}')
print(f'Средняя оценка лекторов по SQL: {avg_sql_lecturers:.1f}')