import tkinter as tk
from tkinter import ttk, messagebox
import random
import string


def generate_password():
    """Обработка события: генерация пароля."""
    # Проверка деталей: длина
    try:
        length = int(length_var.get())
    except ValueError:
        messagebox.showerror("Ошибка", "Длина должна быть числом!")
        return

    if length < 4:
        messagebox.showwarning("Внимание", "Минимальная длина — 4 символа!")
        return
    if length > 128:
        messagebox.showwarning("Внимание", "Максимальная длина — 128 символов!")
        return

    # Собираем набор символов по выбранным параметрам
    chars = string.ascii_lowercase
    if digits_var.get():
        chars += string.digits
    if upper_var.get():
        chars += string.ascii_uppercase
    if symbols_var.get():
        chars += "!@#$%^&*()-_=+[]{};:,.<>?"

    if not chars:
        messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов!")
        return

    # Генерация
    password = "".join(random.choice(chars) for _ in range(length))
    password_var.set(password)


def copy_password():
    """Копирование пароля в буфер обмена."""
    pwd = password_var.get()
    if not pwd or pwd == "Пароль появится здесь":
        messagebox.showinfo("Инфо", "Сначала сгенерируйте пароль!")
        return
    root.clipboard_clear()
    root.clipboard_append(pwd)
    messagebox.showinfo("Готово", "Пароль скопирован в буфер обмена!")


# --- Главное окно ---
root = tk.Tk()
root.title("Генератор паролей (Tkinter)")
root.geometry("420x500")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

# Заголовок
ttk.Label(main_frame, text="🔐 Генератор паролей",
          font=("Arial", 16, "bold")).pack(pady=(0, 15))

# Длина (поле ввода)
ttk.Label(main_frame, text="Длина пароля (4–128):").pack(anchor="w")
length_var = tk.StringVar(value="12")
ttk.Entry(main_frame, textvariable=length_var).pack(fill="x", pady=(0, 10))

# Выбор параметров (чекбоксы)
ttk.Label(main_frame, text="Включить символы:").pack(anchor="w")

digits_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)

ttk.Checkbutton(main_frame, text="Цифры (0-9)",
                variable=digits_var).pack(anchor="w")
ttk.Checkbutton(main_frame, text="Заглавные буквы (A-Z)",
                variable=upper_var).pack(anchor="w")
ttk.Checkbutton(main_frame, text="Спецсимволы (!@#$...)",
                variable=symbols_var).pack(anchor="w")

# Кнопки
btn_frame = ttk.Frame(main_frame)
btn_frame.pack(fill="x", pady=15)
ttk.Button(btn_frame, text="Сгенерировать",
           command=generate_password).pack(side="left", expand=True, fill="x", padx=(0, 5))
ttk.Button(btn_frame, text="Копировать",
           command=copy_password).pack(side="left", expand=True, fill="x", padx=(5, 0))

# Вывод результата
ttk.Label(main_frame, text="Ваш пароль:").pack(anchor="w")
password_var = tk.StringVar(value="Пароль появится здесь")
result_entry = ttk.Entry(main_frame, textvariable=password_var,
                         font=("Courier", 12), state="readonly")
result_entry.pack(fill="x", ipady=8, pady=(0, 10))

root.mainloop()
