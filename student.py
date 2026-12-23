from dataclasses import dataclass, field

SUBJECTS = ("Математика", "Python", "Дерекқор")


@dataclass
class Student:
    name: str
    group: str
    grades: dict = field(default_factory=dict)

    def result(self):
        return "—"