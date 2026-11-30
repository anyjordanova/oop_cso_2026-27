from datetime import date
from math import floor


class Person:
    name = ""
    dob = date.today()

    def __init__(self, name: str, dob: date) -> None:
        self.__name = name
        self.__dob = dob

    def get_name(self) -> str:
        return self.__name

    def get_dob(self) -> date:
        return self.__dob

    def calc_age(self) -> str:
        result = date.today() - self.__dob
        return f"{floor(result.days / 365)} years, {floor((result.days % 365) / 30)} months, {floor((result.days % 365) % 30)} days"

    def display(self) -> str:
        return f"Name: {self.__name}, Date of Birth: {self.__dob}, Age: {self.calc_age()}"


class Student(Person):
    _valid_courses = ["Math", "Science", "History", "English", "Geography", "Art", "Music", "PE", "Physics",
                      "Chemistry"]
    _student_count = 1
    _student_course_year = 1

    def __init__(self, name: str, dob: date, course_name: str = _valid_courses[0],
                 course_year: int = _student_course_year) -> None:
        super().__init__(name, dob)

        # Assign student number
        self.__student_num = Student._student_count
        # Update student count
        Student._student_count += 1

        # Validate course name
        if course_name not in Student._valid_courses:
            self.__course_name = Student._valid_courses[0]
        else:
            self.__course_name = course_name

        # Validate course year
        if course_year < 1:
            self.__course_year = Student._student_course_year
        else:
            self.__course_year = course_year

    @staticmethod
    def get_valid_courses() -> list[str]:
        return list(Student._valid_courses)
    
    @staticmethod
    def add_course(new_course) -> bool:
        if new_course.lower() not in Student._valid_courses:
            Student._valid_courses.append(new_course.lower())
            print(f"Course {new_course} added.")
            return True
        print(f"Course {new_course} already present in the list.")
        return False
        
        

if __name__ == "__main__":
    p1 = Person("John", date(1990, 5, 15))
    print(f"Name: {p1.get_name()}")
    print(f"Date of Birth: {p1.get_dob()}")
    print(f"Age: {p1.calc_age()}")
