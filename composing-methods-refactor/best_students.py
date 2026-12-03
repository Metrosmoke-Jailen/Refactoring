
"""Manage student graduation and employer notifications."""

MIN_GPA = 2.5
TOP_STUDENT_PERCENTILE = 0.9


class Employer:
    """Represent an employer receiving student contact information."""

    def __init__(self, name):
        self.name = name

    def send(self, students):
        """Send student contact information to the employer."""
        print(
            "Students' contact info were sent to",
            self.name + "."
        )


class Student:
    """Represent a student and their academic information."""

    def __init__(self, gpa, name):
        self.gpa = gpa
        self.name = name

    def get_gpa(self):
        """Return the student's GPA."""
        return self.gpa

    def send_congrat_email(self):
        """Send a graduation congratulation message."""
        print(
            "Congrats",
            self.name + ". You graduated successfully!"
        )


class School:
    """Manage students and graduation activities."""

    def __init__(self, students):
        self.students = students

    def get_passed_students(self):
        """Return students who meet the minimum GPA."""
        return [
            student
            for student in self.students
            if student.get_gpa() > MIN_GPA
        ]

    def print_graduated_students(self):
        """Display the names of graduated students."""
        print("*** Students who graduated ***")

        for student in self.get_passed_students():
            print(student.name)

        print("****************************")

    def send_congratulation_emails(self):
        """Send congratulation emails to graduated students."""
        for student in self.get_passed_students():
            student.send_congrat_email()

    def get_top_students(self):
        """Return the top 10 percent of graduated students."""
        passed_students = sorted(
            self.get_passed_students(),
            key=lambda student: student.get_gpa()
        )

        top_student_index = int(
            TOP_STUDENT_PERCENTILE * len(passed_students)
        )

        return passed_students[top_student_index:]

    def notify_top_employers(self):
        """Send top students' contact information to employers."""
        top_employers = [
            Employer("Microsoft"),
            Employer("Free Software Foundation"),
            Employer("Google")
        ]

        top_students = self.get_top_students()

        for employer in top_employers:
            employer.send(top_students)

    def process_graduation(self):
        """Coordinate the school's graduation process."""
        self.print_graduated_students()
        self.send_congratulation_emails()
        self.notify_top_employers()


def main():
    """Create students and process their graduation."""

    students = [
        Student(2.1, "donald"),
        Student(2.3, "william"),
        Student(2.7, "toro"),
        Student(3.9, "lili"),
        Student(3.2, "kami"),
        Student(3.0, "sarah")
    ]

    school = School(students)
    school.process_graduation()


if __name__ == "__main__":
    main()
