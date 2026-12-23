from dataclasses import dataclass, field

SUBJECTS = ("Математика", "Python", "Дерекқор")


@dataclass
class Student:
    name: str
    group: str
    grades: dict = field(default_factory=dict)

    def average(self):
        return sum(self.grades.values()) / len(self.grades)

    def level(self):
        score = self.average()
        if score >= 90:
            return "өте жақсы"
        if score >= 75:
            return "жақсы"
        if score >= 50:
            return "қанағаттанарлық"
        return "қанағаттанарлықсыз"

    def result(self):
        return f"{self.average():.1f} ({self.level()})"