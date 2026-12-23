import unittest

from student import Student


class TestStudent(unittest.TestCase):
    def test_excellent(self):
        s = Student("А", "п-24-65", {"Математика": 95, "Python": 92, "Дерекқор": 90})
        self.assertEqual(s.result(), "92.3 (өте жақсы)")

    def test_good(self):
        
        s = Student("Ә", "п-24-65", {"Математика": 80, "Python": 85, "Дерекқор": 75})
        self.assertEqual(s.result(), "80.0 (жақсы)")

    def test_satisfactory(self):
        s = Student("Б", "п-24-65", {"Математика": 55, "Python": 60, "Дерекқор": 50})
        self.assertEqual(s.result(), "55.0 (қанағаттанарлық)")

    def test_empty_grades(self):
        s = Student("В", "п-24-65")
        self.assertEqual(s.average(), 0.0)
        self.assertEqual(s.result(), "бағалар жоқ")


if __name__ == "__main__":
    unittest.main()