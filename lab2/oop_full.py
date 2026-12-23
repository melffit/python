import os
from dataclasses import dataclass, field


class StudentNotFoundError(Exception):
    def __init__(self, message: str = "студент не найден"):
        super().__init__(message)


class SpecialtyNotFoundError(Exception):
    def __init__(self, message: str = "специальность не найдена"):
        super().__init__(message)


class DisciplineNotAvailableError(Exception):
    def __init__(self, message: str = "дисциплина не предусмотрена для специальности студента"):
        super().__init__(message)


class EnrollmentError(Exception):
    def __init__(self, message: str = "ошибка записи или отчисления с дисциплины"):
        super().__init__(message)


class InvalidGradeError(Exception):
    def __init__(self, message: str = "оценка должна быть целым числом от 1 до 10"):
        super().__init__(message)


SPECIALTIES = [
    "радиофизика",
    "кибербезопасность",
    "прикладная информатика",
    "интеллектуальная электроника",
]

DEP_SPECIALTY = {
    "радиофизика": [
        "кафедра радиофизики и цифровых медиа технологий",
        "кафедра квантовой радиофизики и оптоэлектроники",
        "кафедра физической электроники и нанотехнологий",
        "кафедра информатики и компьютерных систем",
        "кафедра физики и аэрокосмических технологий",
        "кафедра высшей математики и математической физики",
        "кафедра системного анализа и компьютерного моделирования",
        "кафедра интеллектуальных систем",
    ],
    "кибербезопасность": [
        "кафедра кибербезопасности и информационных технологий",
        "кафедра информатики и компьютерных систем",
        "кафедра интеллектуальных систем",
        "кафедра высшей математики и математической физики",
        "кафедра системного анализа и компьютерного моделирования",
        "кафедра радиофизики и цифровых медиа технологий",
        "кафедра физики и аэрокосмических технологий",
        "кафедра квантовой радиофизики и оптоэлектроники",
    ],
    "прикладная информатика": [
        "кафедра интеллектуальных систем",
        "кафедра системного анализа и компьютерного моделирования",
        "кафедра информатики и компьютерных систем",
        "кафедра высшей математики и математической физики",
        "кафедра физики и аэрокосмических технологий",
        "кафедра радиофизики и цифровых медиа технологий",
        "кафедра квантовой радиофизики и оптоэлектроники",
        "кафедра кибербезопасности и информационных технологий",
    ],
    "интеллектуальная электроника": [
        "кафедра информатики и компьютерных систем",
    ],
}

CURRICULUM = {
    "радиофизика": {
        "кафедра высшей математики и математической физики": [
            ("математический анализ", 1),
            ("агила", 1),
            ("математический анализ", 2),
            ("ду", 3),
        ],
        "кафедра информатики и компьютерных систем": [
            ("программирование на c++", 1),
            ("программирование на c++", 2),
        ],
        "кафедра физики и аэрокосмических технологий": [
            ("эим", 2),
            ("оптика", 3),
            ("квантовая физика", 4),
            ("тдисф", 5),
        ],
        "кафедра системного анализа и компьютерного моделирования": [
            ("твимс", 3),
            ("базы данных", 4),
            ("имитационное моделирование", 4),
        ],
        "кафедра радиофизики и цифровых медиа технологий": [
            ("теория колебаний и волн", 5),
            ("прикладная электродинамика", 6),
            ("цифровая обработка сигналов", 6),
            ("стат рф и теория информации", 6),
            ("электронные приборы микроволнового диапазона", 7),
            ("обратные задачи радиофизики", 7),
        ],
        "кафедра интеллектуальных систем": [
            ("искусственный интеллект и методы машинного обучения", 5),
        ],
        "кафедра квантовой радиофизики и оптоэлектроники": [
            ("квантовая радиофизика", 7),
        ],
    },
    "прикладная информатика": {
        "кафедра высшей математики и математической физики": [
            ("математический анализ", 1),
            ("агила", 1),
            ("ду", 3),
        ],
        "кафедра информатики и компьютерных систем": [
            ("программирование на c++", 1),
            ("программирование на c++", 2),
        ],
        "кафедра интеллектуальных систем": [
            ("алгоритмы и структуры данных", 2),
            ("программирование на python", 3),
            ("искусственный интеллект и методы машинного обучения", 4),
        ],
        "кафедра системного анализа и компьютерного моделирования": [
            ("твимс", 3),
            ("базы данных", 3),
            ("имитационное моделирование", 4),
            ("дискретно-событийное моделирование", 6),
            ("анализ больших данных", 7),
            ("анализ биомедицинских изображений", 7),
        ],
        "кафедра физики и аэрокосмических технологий": [
            ("эим", 2),
            ("оптика", 3),
            ("квантовая физика", 4),
            ("тдисф", 5),
        ],
        "кафедра радиофизики и цифровых медиа технологий": [
            ("теория информации и стат рф", 5),
            ("цифровая обработка сигналов", 6),
        ],
        "кафедра квантовой радиофизики и оптоэлектроники": [
            ("квантовая радиофизика и оптоэлектроника", 7),
        ],
        "кафедра кибербезопасности и информационных технологий": [
            ("компьютерные сети", 5),
            ("методы оптимизации и исследование операций", 6),
        ],
    },
    "кибербезопасность": {
        "кафедра высшей математики и математической физики": [
            ("математический анализ", 1),
            ("агила", 1),
            ("ду", 3),
        ],
        "кафедра информатики и компьютерных систем": [
            ("программирование на c++", 1),
            ("программирование на c++", 2),
        ],
        "кафедра интеллектуальных систем": [
            ("алгоритмы и структуры данных", 2),
            ("программирование на python", 3),
            ("искусственный интеллект и методы машинного обучения", 4),
        ],
        "кафедра системного анализа и компьютерного моделирования": [
            ("базы данных", 3),
            ("твимс", 3),
            ("имитационное моделирование", 4),
        ],
        "кафедра физики и аэрокосмических технологий": [
            ("эим", 2),
            ("оптика", 3),
            ("квантовая физика", 4),
            ("тдисф", 5),
        ],
        "кафедра радиофизики и цифровых медиа технологий": [
            ("теория информации и стат рф", 5),
            ("прикладная электродинамика", 6),
            ("цифровая обработка сигналов", 6),
        ],
        "кафедра квантовой радиофизики и оптоэлектроники": [
            ("квантовая радиофизика и оптоэлектроника", 7),
        ],
        "кафедра кибербезопасности и информационных технологий": [
            ("компьютерные сети", 5),
            ("методы оптимизации и исследование операций", 6),
            ("системы связи и сети передачи информации", 7),
            ("безопасность информационных систем", 7),
        ],
    },
    "интеллектуальная электроника": {
        "кафедра информатики и компьютерных систем": [
            ("программирование на c++", 1),
            ("программирование на c++", 2),
        ],
    },
}


@dataclass
class Discipline:
    name: str
    semester: int
    department_name: str
    grades: dict[int, int] = field(default_factory=dict)  # student_id -> grade

    def average_grade(self) -> float | None:
        if not self.grades:
            return None
        return sum(self.grades.values()) / len(self.grades)


@dataclass
class Department:
    name: str
    disciplines: dict[str, Discipline] = field(default_factory=dict)


@dataclass
class Student:
    student_id: int
    full_name: str
    specialty: str
    semester: int = 1
    records: dict[str, int | None] = field(default_factory=dict)  # discipline_name -> grade

    def average_grade(self) -> float | None:
        scored = [g for g in self.records.values() if g is not None]
        if not scored:
            return None
        return sum(scored) / len(scored)


class Faculty:
    def __init__(self, title: str = "Факультет радиофизики и компьютерных технологий"):
        self.title = title
        self.students: dict[int, Student] = {}
        self.departments: dict[str, Department] = {}
        self._next_id = 1
        self._init_departments()

    def _init_departments(self) -> None:
        for specialty, dept_map in CURRICULUM.items():
            if specialty not in DEP_SPECIALTY:
                continue
            for dept_name, items in dept_map.items():
                dept = self.departments.setdefault(dept_name, Department(name=dept_name))
                for disc_name, sem in items:
                    key = disc_name.strip().lower()
                    dept.disciplines.setdefault(
                        key,
                        Discipline(name=key, semester=sem, department_name=dept_name),
                    )

    def _get_student(self, student_id: int) -> Student:
        student = self.students.get(student_id)
        if not student:
            raise StudentNotFoundError(f"студент с ID {student_id} не найден")
        return student

    def _find_discipline_for_specialty(self, specialty: str, discipline_name: str) -> Discipline:
        key = discipline_name.strip().lower()
        allowed_depts = DEP_SPECIALTY.get(specialty, [])
        spec_curriculum = CURRICULUM.get(specialty, {})

        for dept_name, pairs in spec_curriculum.items():
            if dept_name not in allowed_depts:
                continue
            for disc_name, sem in pairs:
                if disc_name.strip().lower() == key:
                    dept = self.departments[dept_name]
                    return dept.disciplines.setdefault(
                        key,
                        Discipline(name=key, semester=sem, department_name=dept_name),
                    )
        raise DisciplineNotAvailableError(
            f"дисциплина '{key}' не читается для специальности '{specialty}'"
        )

    def enroll_student(self, full_name: str, specialty: str) -> int:
        spec = specialty.strip().lower()
        if spec not in CURRICULUM:
            raise SpecialtyNotFoundError(f"неизвестная специальность: '{specialty}'")
        student_id = self._next_id
        self._next_id += 1
        self.students[student_id] = Student(
            student_id=student_id,
            full_name=full_name.strip(),
            specialty=spec,
        )
        return student_id

    def expel_student(self, student_id: int) -> None:
        student = self._get_student(student_id)
        for dept in self.departments.values():
            for disc in dept.disciplines.values():
                disc.grades.pop(student.student_id, None)
        del self.students[student_id]

    def add_discipline_to_student(self, student_id: int, discipline_name: str) -> Discipline:
        student = self._get_student(student_id)
        disc = self._find_discipline_for_specialty(student.specialty, discipline_name)
        if disc.name in student.records:
            raise EnrollmentError(f"студент уже записан на '{disc.name}'")
        student.records[disc.name] = None
        disc.grades.setdefault(student.student_id, None)  # type: ignore[arg-type]
        disc.grades.pop(student.student_id, None)
        return disc

    def remove_discipline_from_student(self, student_id: int, discipline_name: str) -> None:
        student = self._get_student(student_id)
        key = discipline_name.strip().lower()
        if key not in student.records:
            raise EnrollmentError(f"студент не записан на '{key}'")
        del student.records[key]
        for dept in self.departments.values():
            if key in dept.disciplines:
                dept.disciplines[key].grades.pop(student_id, None)

    def set_grade(self, student_id: int, discipline_name: str, grade: int) -> None:
        if not isinstance(grade, int) or isinstance(grade, bool) or not (1 <= grade <= 10):
            raise InvalidGradeError()
        student = self._get_student(student_id)
        key = discipline_name.strip().lower()
        if key not in student.records:
            raise EnrollmentError(f"нельзя выставить оценку: студент не записан на '{key}'")
        student.records[key] = grade
        disc = self._find_discipline_for_specialty(student.specialty, key)
        disc.grades[student_id] = grade

    def advance_semester(self, student_id: int) -> int:
        student = self._get_student(student_id)
        sem_map = {
            disc_name.strip().lower(): sem
            for pairs in CURRICULUM.get(student.specialty, {}).values()
            for disc_name, sem in pairs
        }
        current_courses = [
            name for name in student.records if sem_map.get(name) == student.semester
        ]
        if not current_courses:
            raise EnrollmentError("у студента нет записанных дисциплин в текущем семестре")
        for name in current_courses:
            grade = student.records[name]
            if grade is None or grade < 4:
                raise EnrollmentError(
                    f"не сдана дисциплина '{name}' (оценка: {grade})"
                )
        student.semester += 1
        return student.semester


def _resolve_report_path(filename: str) -> str:
    cleaned = filename.strip() or "report.txt"
    if not cleaned.endswith(".txt"):
        cleaned += ".txt"
    base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    return os.path.join(base_dir, cleaned)


def generate_student_report(faculty: Faculty, student_id: int, filename: str) -> str:
    student = faculty._get_student(student_id)
    path = _resolve_report_path(filename)
    lines = [
        f"Ведомость успеваемости студента: {student.full_name} (ID {student.student_id})",
        f"Факультет: {faculty.title}",
        f"Специальность: {student.specialty}",
        f"Текущий семестр: {student.semester}",
        "-" * 60,
    ]
    if not student.records:
        lines.append("Дисциплины не выбраны.")
    else:
        for disc_name, grade in sorted(student.records.items()):
            disc = faculty._find_discipline_for_specialty(student.specialty, disc_name)
            grade_str = "не выставлена" if grade is None else str(grade)
            lines.append(f"- {disc_name} | {disc.department_name} | оценка: {grade_str}")

    avg = student.average_grade()
    avg_str = "нет оценок" if avg is None else f"{avg:.2f}"
    lines.append("-" * 60)
    lines.append(f"Средний балл: {avg_str}")

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return path


def generate_discipline_report(faculty: Faculty, discipline_name: str, filename: str) -> str:
    key = discipline_name.strip().lower()
    matched: list[Discipline] = []
    for dept in faculty.departments.values():
        if key in dept.disciplines:
            matched.append(dept.disciplines[key])
    if not matched:
        raise DisciplineNotAvailableError(f"дисциплина '{key}' не найдена")

    path = _resolve_report_path(filename)
    lines = [
        f"Ведомость по дисциплине: {key}",
        f"Факультет: {faculty.title}",
        "-" * 60,
    ]
    for disc in matched:
        lines.append(f"Кафедра: {disc.department_name} (семестр {disc.semester})")
        students_with_disc = [
            s for s in faculty.students.values() if key in s.records
        ]
        if not students_with_disc:
            lines.append("  Студенты не записаны.")
        else:
            for s in students_with_disc:
                g = s.records[key]
                g_str = "не выставлена" if g is None else str(g)
                lines.append(f"  - {s.full_name} (ID {s.student_id}): {g_str}")
        avg = disc.average_grade()
        avg_str = "нет оценок" if avg is None else f"{avg:.2f}"
        lines.append(f"  Средний балл по кафедре: {avg_str}")
        lines.append("-" * 60)

    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return path


def print_menu() -> None:
    print("\n=== Система управления факультетом ===")
    print("1. Зачислить студента")
    print("2. Отчислить студента")
    print("3. Записать студента на дисциплину")
    print("4. Удалить дисциплину у студента")
    print("5. Выставить оценку студенту")
    print("6. Перевести студента на следующий семестр")
    print("7. Ведомость по студенту (.txt)")
    print("8. Ведомость по дисциплине (.txt)")
    print("0. Выход")


def main() -> None:
    faculty = Faculty()
    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()
        try:
            if choice == "1":
                name = input("Введите ФИО студента: ").strip()
                specialty_name = input("Введите специальность: ").strip().lower()
                student_id = faculty.enroll_student(name, specialty_name)
                print(f"Студент '{name}' зачислен. ID: {student_id}")
            elif choice == "2":
                student_id = int(input("Введите ID студента: ").strip())
                faculty.expel_student(student_id)
                print("Студент отчислен.")
            elif choice == "3":
                student_id = int(input("Введите ID студента: ").strip())
                discipline_name = input("Введите название дисциплины: ").strip().lower()
                disc = faculty.add_discipline_to_student(student_id, discipline_name)
                print(f"Студент записан на '{disc.name}' ({disc.department_name}).")
            elif choice == "4":
                student_id = int(input("Введите ID студента: ").strip())
                discipline_name = input("Введите название дисциплины: ").strip().lower()
                faculty.remove_discipline_from_student(student_id, discipline_name)
                print(f"Дисциплина '{discipline_name}' удалена.")
            elif choice == "5":
                student_id = int(input("Введите ID студента: ").strip())
                discipline_name = input("Введите название дисциплины: ").strip().lower()
                grade = int(input("Введите оценку (1-10): ").strip())
                faculty.set_grade(student_id, discipline_name, grade)
                print(f"Оценка {grade} выставлена за '{discipline_name}'.")
            elif choice == "6":
                student_id = int(input("Введите ID студента: ").strip())
                new_sem = faculty.advance_semester(student_id)
                print(f"Студент переведён на {new_sem} семестр.")
            elif choice == "7":
                student_id = int(input("Введите ID студента: ").strip())
                filename = input("Имя файла для ведомости: ").strip()
                path = generate_student_report(faculty, student_id, filename)
                print(f"Ведомость сохранена: {path}")
            elif choice == "8":
                discipline_name = input("Введите название дисциплины: ").strip().lower()
                filename = input("Имя файла для ведомости: ").strip()
                path = generate_discipline_report(faculty, discipline_name, filename)
                print(f"Ведомость сохранена: {path}")
            elif choice == "0":
                print("Выход из программы.")
                break
            else:
                print("Неизвестный пункт меню.")
        except ValueError:
            print("Ошибка ввода: ожидалось целое число.")
        except (
            StudentNotFoundError,
            SpecialtyNotFoundError,
            DisciplineNotAvailableError,
            EnrollmentError,
            InvalidGradeError,
        ) as exc:
            print(f"Ошибка: {exc}")


if __name__ == "__main__":
    main()
