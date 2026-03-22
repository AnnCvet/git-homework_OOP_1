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



class Mentor:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # Словарь для хранения оценок за лекции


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


if __name__ == "__main__":

    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    student = Student('Алёхина', 'Ольга', 'Ж')

    student.courses_in_progress += ['Python', 'Java']
    lecturer.courses_attached += ['Python', 'C++']
    reviewer.courses_attached += ['Python', 'C++']

    print(student.rate_lecture(lecturer, 'Python', 7))  # None (успешно)
    print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка: лектор не ведет этот курс
    print(student.rate_lecture(lecturer, 'C++', 8))  # Ошибка: вы не записаны на этот курс
    print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка: передан не лектор
    print(lecturer.grades)  # {'Python': [7]}