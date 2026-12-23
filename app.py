import ctypes
import tkinter as tk

from tkinter import messagebox, ttk


from database import Database
from student import SUBJECTS, Student

BG = "#f4f6fb"
BLUE = "#3b5bdb"

LETTERS = dict(zip(
    (81, 87, 69, 82, 84, 89, 85, 73, 79, 80, 219, 221,
     65, 83, 68, 70, 71, 72, 74, 75, 76, 186, 222,
     90, 88, 67, 86, 66, 78, 77, 188, 190),
    "йцукенгшщзхъфывапролджэячсмитьбю"))
LETTERS.update({50: "ә", 51: "і", 52: "ң", 53: "ғ", 56: "ү",
                57: "ұ", 48: "қ", 189: "ө", 187: "һ"})
SIGNS = {192: "()", 49: '"!', 54: ",;", 55: ".:", 191: "№?"}


def kazakh_key(event):
    layout = ctypes.windll.user32.GetKeyboardLayout(0) & 0xFFFF
    if layout != 0x043F or event.state & 4:
        return None
    shift = bool(event.state & 1)
    if event.keycode in LETTERS:
        letter = LETTERS[event.keycode]
        if shift != bool(event.state & 2):
            letter = letter.upper()
    elif event.keycode in SIGNS:
        letter = SIGNS[event.keycode][shift]
    else:
        return None
    if event.widget.selection_present():
        event.widget.delete("sel.first", "sel.last")
    event.widget.insert("insert", letter)
    return "break"
class App:
    def __init__(self, root):
        self.db = Database()
        root.title("Студент үлгерімі")
        root.geometry("900x560")
        root.configure(bg=BG)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10), padding=8,
                        background=BLUE, foreground="white", borderwidth=0)
        style.map("TButton", background=[("active", "#2f4ac0")])
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

        tk.Label(root, text="Студент үлгерімін есептеу", bg=BLUE, fg="white",
                 font=("Segoe UI", 18, "bold"), pady=14).pack(fill="x")

        form = ttk.Frame(root, padding=15)
        form.pack(fill="x")
        self.entries = []
        for column, title in enumerate(("Аты-жөні", "Тобы", *SUBJECTS)):
            ttk.Label(form, text=title).grid(row=0, column=column, sticky="w", padx=5)
            entry = ttk.Entry(form, width=22 if column == 0 else 13)
            entry.grid(row=1, column=column, sticky="ew", padx=5, pady=4)
            form.columnconfigure(column, weight=1)
            self.entries.append(entry)
        for entry in self.entries:
            entry.bind("<KeyPress>", kazakh_key)

        buttons = ttk.Frame(root, padding=(20, 0))
        buttons.pack(fill="x")
        for text, command in (("Қосу", self.add), ("Өшіру", self.delete),
                      ("Тазалау", self.clear_all), ("Үлгі деректер", self.sample)):
            ttk.Button(buttons, text=text, command=command).pack(side="left", padx=(0, 8))

        columns = ("Аты-жөні", "Тобы", *SUBJECTS, "Нәтиже")
        self.table = ttk.Treeview(root, columns=columns, show="headings")
        for name in columns:
            self.table.heading(name, text=name)
            self.table.column(name, width=90, anchor="center")
        self.table.column("Аты-жөні", width=170, anchor="w")
        self.table.column("Нәтиже", width=220)
        self.table.pack(fill="both", expand=True, padx=20, pady=15)
        self.refresh()

    def add(self):
        name, group, *values = [entry.get().strip() for entry in self.entries]
        if not name or not group:
            messagebox.showwarning("Қате", "Аты-жөні мен тобын енгізіңіз")
            return
        grades = {}
        for subject, value in zip(SUBJECTS, values):
            if not value:
                continue
            if not value.isdecimal() or int(value) > 100:
                messagebox.showwarning("Қате", f"{subject}: 0–100 аралығында сан енгізіңіз")
                return
            grades[subject] = int(value)
        self.db.add(Student(name, group, grades))
        self.clear()
        self.refresh()

    def delete(self):
        if not self.table.selection():
            messagebox.showinfo("Өшіру", "Алдымен кестеден студентті таңдаңыз")
            return
        for item in self.table.selection():
            self.db.delete(int(item))
        self.refresh()

    def clear(self):
        for entry in self.entries:
            entry.delete(0, "end")

    def clear_all(self):
        self.clear()
        if self.db.all() and messagebox.askyesno("Тазалау", "Барлық студентті өшіру керек пе?"):
            for student_id, _ in self.db.all():
                self.db.delete(student_id)
            self.refresh()

    def sample(self):
        for student in (
            Student("Айбек Серіков", "ИС-21", dict(zip(SUBJECTS, (95, 92, 90)))),
            Student("Дана Ахметова", "ИС-21", dict(zip(SUBJECTS, (80, 85, 75)))),
            Student("Нұрлан Омаров", "ИС-22", dict(zip(SUBJECTS, (55, 60, 50)))),
            Student("Әсел Жұмабек", "ИС-22"),
             ):
            if all((s.name, s.group) != (student.name, student.group) for _, s in self.db.all()):
                self.db.add(student)
        self.refresh()

    def refresh(self):
        self.table.delete(*self.table.get_children())
        for student_id, student in self.db.all():
            grades = [student.grades.get(subject, "—") for subject in SUBJECTS]
            self.table.insert("", "end", iid=str(student_id),
                              values=(student.name, student.group, *grades, student.result()))


if __name__ == "__main__":
    window = tk.Tk()
    App(window)
    window.mainloop()