import tkinter as tk
import random 

wind = tk.Tk()
label = tk.Label(wind, text="")
label.pack(pady=15)
wind.geometry("300x150")

def say():
    message = ["Ты сегодня сделаешь что-то крутое!",
               "Сегодня — хороший день для чая.",
               "Твоя следующая оценка — 5!"]
    r = random.choice(message)
    label.config(text=r)

button = tk.Button(wind, text="Скажи мне что-нибудь", command=say)
button.pack()
wind.mainloop()