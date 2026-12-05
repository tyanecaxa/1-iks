import tkinter as tk
import random 

secret = random.randint(1, 100)
wind = tk.Tk()
wind.geometry("300x150")

n = 0
attempt = tk.Label(wind, text=f"Количество попыток: {n}")
attempt.pack(side='top', anchor='w')

label = tk.Label(wind, text="Число загадано")
tx = ''
label.pack(pady=15)

entry = tk.Entry(wind)
entry.pack(pady=15)

def num():
    global tx
    try:
        guess = int(entry.get())
    except ValueError:
        label.config(text="Введите число!")
        return

    if guess == secret:
        label.config(text="Ты угадал!")
        tx = "Ты угадал!"
    elif guess < secret:
        label.config(text="Больше!")
    else:
        label.config(text="Меньше!")

def at():
    global n
    n += 1
    attempt.config(text=f'Количество попыток: {n}')

def all_f():
    global tx
    num()
    if tx != "Ты угадал!":
        at()

button = tk.Button(wind, text="Угадать", command=all_f)
button.pack()
wind.mainloop()