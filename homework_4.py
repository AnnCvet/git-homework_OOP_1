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
            return 'Ошибка: передан не лектор'

        if course not in self.courses_in_progress:
            return 'Ошибка: вы не записаны на этот курс'

        if course not in lecturer.courses_attached:
            return 'Ошибка: лектор не ведет этот курс'

        if not (1 <= grade <= 10):
            return 'Ошибка: оценка должна быть от 1 до 10'

        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]

    def average_grade(self):

        if not self.grades:
            return 0

        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)

        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):

        courses_in_progress_str = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'нет'
        finished_courses_str = ', '.join(self.finished_courses) if self.finished_courses else 'нет'
        avg_grade = self.average_grade()

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):

        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):

        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __eq__(self, other):

        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __ne__(self, other):

        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() != other.average_grade()

    def __gt__(self, other):

        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):

        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() >= other.average_grade()


class Mentor:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):

        return f"Имя: {self.name}\nФамилия: {self.surname}"


class Lecturer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # Словарь для хранения оценок за лекции

    def average_grade(self):

        if not self.grades:
            return 0

        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)

        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):

        avg_grade = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")

    def __lt__(self, other):

        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):

        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __eq__(self, other):

        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __ne__(self, other):

        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() != other.average_grade()

    def __gt__(self, other):

        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):

        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() >= other.average_grade()


class Reviewer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):

        if isinstance(student, Student):
            if course in self.courses_attached:
                if course in student.courses_in_progress:
                    if course in student.grades:
                        student.grades[course] += [grade]
                    else:
                        student.grades[course] = [grade]
                else:
                    return 'Ошибка: студент не записан на этот курс'
            else:
                return 'Ошибка: вы не являетесь проверяющим на этом курсе'
        else:
            return 'Ошибка: передан не студент'

    def __str__(self):

        return f"Имя: {self.name}\nФамилия: {self.surname}"


def average_hw_grade_for_course(students_list, course_name):

    all_grades = []

    for student in students_list:
        if not isinstance(student, Student):
            continue

        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])

    if not all_grades:
        return 0

    return sum(all_grades) / len(all_grades)


def average_lecture_grade_for_course(lecturers_list, course_name):

    all_grades = []

    for lecturer in lecturers_list:
        if not isinstance(lecturer, Lecturer):
            continue

        if course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])

    if not all_grades:
        return 0

    return sum(all_grades) / len(all_grades)



if __name__ == "__main__":

    reviewer1 = Reviewer('Пётр', 'Петров')
    reviewer2 = Reviewer('Анна', 'Смирнова')

    # 2 лектора (Lecturer)
    lecturer1 = Lecturer('Иван', 'Иванов')
    lecturer2 = Lecturer('Мария', 'Соколова')
    lecturer3 = Lecturer('Сергей', 'Кузнецов')  # Третий для демонстрации


    student1 = Student('Ruoy', 'Eman', 'муж')
    student2 = Student('Алёхина', 'Ольга', 'жен')
    student3 = Student('Смирнов', 'Алексей', 'муж')  # Третий для демонстрации


    student1.courses_in_progress += ['Python', 'Git']
    student1.finished_courses += ['Введение в программирование']

    student2.courses_in_progress += ['Python', 'Java']
    student2.finished_courses += ['Алгоритмы и структуры данных']

    student3.courses_in_progress += ['Python', 'C++']
    student3.finished_courses += ['Базы данных']


    lecturer1.courses_attached += ['Python', 'C++']
    lecturer2.courses_attached += ['Python', 'Java']
    lecturer3.courses_attached += ['Python', 'Git']


    reviewer1.courses_attached += ['Python', 'C++']
    reviewer2.courses_attached += ['Python', 'Java']


    print("1. ВЫСТАВЛЕНИЕ ОЦЕНОК СТУДЕНТАМ:")
    reviewer1.rate_hw(student1, 'Python', 10)
    reviewer1.rate_hw(student1, 'Python', 9)
    reviewer1.rate_hw(student1, 'Git', 8)

    reviewer2.rate_hw(student2, 'Python', 9)
    reviewer2.rate_hw(student2, 'Python', 8)
    reviewer2.rate_hw(student2, 'Java', 7)

    reviewer1.rate_hw(student3, 'Python', 10)
    reviewer1.rate_hw(student3, 'Python', 9)
    reviewer1.rate_hw(student3, 'C++', 8)

    print("Оценки выставлены")
    print()


    print("2. ВЫСТАВЛЕНИЕ ОЦЕНОК ЛЕКТОРАМ:")
    student1.rate_lecture(lecturer1, 'Python', 10)
    student1.rate_lecture(lecturer1, 'Python', 9)
    student2.rate_lecture(lecturer1, 'Python', 8)
    student3.rate_lecture(lecturer1, 'Python', 9)

    student1.rate_lecture(lecturer2, 'Python', 9)
    student2.rate_lecture(lecturer2, 'Python', 10)
    student2.rate_lecture(lecturer2, 'Java', 9)
    student3.rate_lecture(lecturer2, 'Python', 8)

    student1.rate_lecture(lecturer3, 'Python', 9)
    student1.rate_lecture(lecturer3, 'Git', 10)
    student3.rate_lecture(lecturer3, 'Python', 8)

    print("Оценки выставлены")
    print()


    print("3. СРЕДНИЕ ОЦЕНКИ СТУДЕНТОВ:")
    print(f"student1 (Ruoy Eman): {student1.average_grade():.2f}")
    print(f"student2 (Алёхина Ольга): {student2.average_grade():.2f}")
    print(f"student3 (Смирнов Алексей): {student3.average_grade():.2f}")
    print()


    print("4. СРЕДНИЕ ОЦЕНКИ ЛЕКТОРОВ:")
    print(f"lecturer1 (Иван Иванов): {lecturer1.average_grade():.2f}")
    print(f"lecturer2 (Мария Соколова): {lecturer2.average_grade():.2f}")
    print(f"lecturer3 (Сергей Кузнецов): {lecturer3.average_grade():.2f}")
    print()


    print("5. СТРОКОВОЕ ПРЕДСТАВЛЕНИЕ ОБЪЕКТОВ:")
    print("--- Reviewer ---")
    print(reviewer1)
    print()
    print("--- Lecturer ---")
    print(lecturer1)
    print()
    print("--- Student ---")
    print(student1)
    print()


    print("6. СРАВНЕНИЕ ОБЪЕКТОВ:")
    print(f"student1 > student2: {student1 > student2}")
    print(f"student1 < student2: {student1 < student2}")
    print(f"student1 == student2: {student1 == student2}")
    print()
    print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
    print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
    print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
    print()


    print("7. СРЕДНЯЯ ОЦЕНКА ЗА ДОМАШНИЕ ЗАДАНИЯ ПО КУРСАМ:")
    students_list = [student1, student2, student3]

    python_hw_avg = average_hw_grade_for_course(students_list, 'Python')
    git_hw_avg = average_hw_grade_for_course(students_list, 'Git')
    java_hw_avg = average_hw_grade_for_course(students_list, 'Java')
    cpp_hw_avg = average_hw_grade_for_course(students_list, 'C++')

    print(f"Средняя оценка за ДЗ по курсу Python: {python_hw_avg:.2f}")
    print(f"Средняя оценка за ДЗ по курсу Git: {git_hw_avg:.2f}")
    print(f"Средняя оценка за ДЗ по курсу Java: {java_hw_avg:.2f}")
    print(f"Средняя оценка за ДЗ по курсу C++: {cpp_hw_avg:.2f}")
    print()


    print("8. СРЕДНЯЯ ОЦЕНКА ЗА ЛЕКЦИИ ПО КУРСАМ:")
    lecturers_list = [lecturer1, lecturer2, lecturer3]

    python_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'Python')
    git_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'Git')
    java_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'Java')
    cpp_lecture_avg = average_lecture_grade_for_course(lecturers_list, 'C++')

    print(f"Средняя оценка за лекции по курсу Python: {python_lecture_avg:.2f}")
    print(f"Средняя оценка за лекции по курсу Git: {git_lecture_avg:.2f}")
    print(f"Средняя оценка за лекции по курсу Java: {java_lecture_avg:.2f}")
    print(f"Средняя оценка за лекции по курсу C++: {cpp_lecture_avg:.2f}")