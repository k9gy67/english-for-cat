import tkinter as tk
from tkinter import messagebox

class GameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Игра для сестры")
        self.root.geometry("500x600")
        root.attributes("-fullscreen", True)
        
        self.current_level = 1
        
        self.setup_level()

    def setup_level(self):
        """Создаёт интерфейс для текущего уровня"""       
        for widget in self.root.winfo_children():
            widget.destroy()

        title_label = tk.Label(
            self.root,
            text="≽^•⩊•^≼",
            foreground="black",
            background="white",
            font=("Arial", 70),
            padx=10,
            pady=10
        )
        title_label.pack()

        if self.current_level == 1:
            instruction = """переведи с английского на русский слово language."""
            self.correct_answer = "язык"
        elif self.current_level == 2:
            instruction = """Отлично! Теперь переведи слово mouse"""
            self.correct_answer = "мышь"
        elif self.current_level == 3:
            instruction = """Молодец! А теперь переведи слово schoolbus"""
            self.correct_answer = "школьный автобус"
        elif self.current_level == 4:
            instruction = """Молодец! теперь переведи twelve"""
            self.correct_answer = "двенадцать"
        elif self.current_level == 5:
            instruction = """теперь попробуй перевести love"""
            self.correct_answer = "любовь"
        elif self.current_level == 6:
            instruction = """Ну а теперь переведи слово police"""
            self.correct_answer = "полиция"
        elif self.current_level == 7:
            instruction = """переходим к предложениям, переведи i like burger"""
            self.correct_answer = "мне нравится бургер"
        elif self.current_level == 8:
            instruction = """переведи the dark triad"""
            self.correct_answer = "темная триада"
        elif self.current_level == 9:
            instruction = """теперь rampage"""
            self.correct_answer = "буйство"
        else:
            instruction = """Ты прошел все уровни! Молодец! 
Нажми ОК, чтобы закончить."""
            self.show_final_screen(instruction)
            return

        instruction_label = tk.Label(
            self.root,
            text=instruction,
            foreground="black",
            background="white",
            font=("Arial", 12),
            justify="left",
            padx=20,
            pady=10
        )
        instruction_label.pack(pady=10)

        self.entry = tk.Entry(self.root, width=70, font=("Arial", 16))
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", self.check_input)
        self.entry.focus()

    def check_input(self, event=None):
        user_input = self.entry.get().strip()
        if user_input == self.correct_answer:
            messagebox.showinfo("молодец", f"Уровень {self.current_level} пройден!")
            # Переходим к следующему уровню
            self.current_level += 1
            self.setup_level()  
        else:
            messagebox.showwarning("Упс!", "уровень не пройден котик дальше не может идти!")

    def show_final_screen(self, instruction):
        """Показывает финальный экран после прохождения всех уровней"""
        for widget in self.root.winfo_children():
            widget.destroy()

        final_label = tk.Label(
            self.root,
            text=instruction,
            foreground="darkgreen",
            background="white",
            font=("Arial", 16, "bold"),
            justify="center",
            padx=20,
            pady=30
        )
        final_label.pack(expand=True)

        finish_button = tk.Button(
            self.root,
            text="Завершить игру",
            command=self.root.destroy,
            font=("Arial", 14),
            bg="lightblue",
            fg="darkblue"
        )
        finish_button.pack(pady=20)

root = tk.Tk()
app = GameApp(root)
root.mainloop()