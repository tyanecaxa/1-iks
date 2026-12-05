import tkinter as tk

wind = tk.Tk()
label = tk.Label(wind, text="")
label.pack(pady=15)
wind.geometry("300x150")

clicks = 0
def on_click():
    global clicks
    clicks += 1
    if clicks == 7:
        label.config(text="Ты настойчив! Вот тебе сюрприз: ты победил!")

button = tk.Button(wind, text="Запустить", command=on_click)
button.pack()
wind.mainloop()       