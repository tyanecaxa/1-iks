import tkinter as tk

wind = tk.Tk()
label = tk.Label(wind, text="")
label.pack(pady=15)
num = tk.Label(wind, text='0')
num.pack()
wind.geometry("300x150")

clicks = 0
def on_click():
    global clicks
    if clicks < 7:
        clicks += 1
    num.config(text=f'{clicks}')
    if clicks == 7:
        label.config(text="Ты настойчив! Вот тебе сюрприз: ты победил!")

button = tk.Button(wind, text="Запустить", command=on_click)
button.pack()
wind.mainloop()       