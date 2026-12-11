import tkinter as tk
import random

root = tk.Tk()
root.title("Найди секретную кнопку")
root.geometry("350x220")

secret = random.randint(0, 3)

buttons = []

def check(i):
    if i == secret:
        buttons[i].config(text="Поздравляем! Ты нашёл секрет!", fg="green")
    else:
        buttons[i].config(text="Попробуй ещё!", fg="red")

for i in range(4):
    btn = tk.Button(
        root,
        text=f"Кнопка {i + 1}",
        width=30,  
        command=lambda i=i: check(i)
    )
    btn.pack(pady=8)
    buttons.append(btn)

root.mainloop()

