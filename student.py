from dataclasses import dataclass, field

SUBJECTS = ("Математика", "Python", "Дерекқор")


@dataclass
class Student:
    name: str
    group: str
    grades: dict = field(default_factory=dict)

    def average(self):
        return sum(self.grades.values()) / len(self.grades)

    def result(self):
        return f"{self.average():.1f}"