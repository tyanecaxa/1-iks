import tkinter as tk

books = {}

wind = tk.Tk()
wind.geometry("500x450")
wind.title("Книжный магазин")

frame = tk.Frame(wind)
frame.pack(pady=20)

f1 = tk.Frame(frame)
f1.pack(side='left', padx=5)
tk.Label(f1, text="Название:").pack(anchor='w')
name_entry = tk.Entry(f1, width=20).pack()
name_label = tk.Label(wind, text="").pack()

f2 = tk.Frame(frame)
f2.pack(side='left', padx=5)
tk.Label(f2, text="Автор:").pack(anchor='w')
autor_entry = tk.Entry(f2, width=10).pack()
autor_label = tk.Label(wind, text="").pack()

def add_book(books):
    try:
        name = str(name_entry.get())
    except ValueError:
        name_label.config(text="Введите название")
        return

red = tk.Button(wind, text="Красный", command=lambda: set_color("red"))
red.pack(pady=10)
yellow = tk.Button(wind, text="Желтый", command=lambda: set_color("yellow"))
yellow.pack(pady=15)
green = tk.Button(wind, text="Зеленый", command=lambda: set_color("green"))
green.pack(pady=20)

wind.mainloop()