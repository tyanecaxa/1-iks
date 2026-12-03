import tkinter as tk

wind = tk.Tk()
wind.geometry("300x160")

def set_color(color):
    wind.configure(bg=color)

red = tk.Button(wind, text="Красный", command=lambda: set_color("red"))
red.pack(pady=10)
yellow = tk.Button(wind, text="Желтый", command=lambda: set_color("yellow"))
yellow.pack(pady=15)
green = tk.Button(wind, text="Зеленый", command=lambda: set_color("green"))
green.pack(pady=20)

wind.mainloop()