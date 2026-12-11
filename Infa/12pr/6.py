import tkinter as tk

STYLE_TEXT = "Bell MT"

COLOR_BG = '#ece7de'
COLOR_CARD = '#f7f4ef'
COLOR_BTN = '#d8d3c8'
COLOR_BTN_HOVER = '#c7c1b4'
COLOR_TEXT = '#434b52'
COLOR_MUTED = '#7d868e'
COLOR_ERR = '#b84a39'

RATES = {
    'USD': ('$', 1 / 83.7995),
    'EUR': ('€', 1 / 91.0482),
    'GBP': ('£', 1 / 108.8891),
    'JPY': ('¥', 1.9135),
}

root = tk.Tk()
root.title("Конвертер валют")
root.geometry("340x360")
root.configure(bg=COLOR_BG, padx=24, pady=20)
root.columnconfigure(0, weight=1)

tk.Label(
    root, text="Конвертер валют",
    bg=COLOR_BG, fg=COLOR_TEXT, font=(STYLE_TEXT, 14, 'bold')
).grid(row=0, column=0, sticky='w', pady=(0, 12))

input_frame = tk.Frame(root, bg=COLOR_CARD, highlightbackground='#d5cfc4', highlightthickness=1)
input_frame.grid(row=1, column=0, sticky='ew', pady=(0, 8))
input_frame.columnconfigure(0, weight=1) 

entry = tk.Entry(
    input_frame, bg=COLOR_CARD, fg=COLOR_TEXT,
    font=(STYLE_TEXT, 13, 'bold'), relief='flat', bd=8, justify='left'
)
entry.grid(row=0, column=0, sticky='ew')
entry.focus()

tk.Label(
    input_frame, text="RUB ₽",
    bg=COLOR_CARD, fg=COLOR_MUTED, font=(STYLE_TEXT, 10, 'bold'), padx=10
).grid(row=0, column=1, sticky='e')

label_err = tk.Label(root, text="", bg=COLOR_BG, fg=COLOR_ERR, font=(STYLE_TEXT, 9))
label_err.grid(row=2, column=0, sticky='w', pady=(0, 6))

card = tk.Frame(root, bg=COLOR_CARD, highlightbackground='#d5cfc4', highlightthickness=1, padx=14, pady=10)
card.grid(row=3, column=0, sticky='ew', pady=(0, 14))
card.columnconfigure(0, weight=1)  
card.columnconfigure(1, weight=1)  

value_labels = {}
grid_row = 0

for idx, (code, (symbol, _)) in enumerate(RATES.items()):
    tk.Label(
        card, text=f"{code} ({symbol})",
        bg=COLOR_CARD, fg=COLOR_MUTED, font=(STYLE_TEXT, 10, 'bold')
    ).grid(row=grid_row, column=0, sticky='w', pady=4)

    val_lbl = tk.Label(
        card, text="0.00",
        bg=COLOR_CARD, fg=COLOR_TEXT, font=(STYLE_TEXT, 11, 'bold')
    )
    val_lbl.grid(row=grid_row, column=1, sticky='e', pady=4)
    value_labels[code] = val_lbl
    grid_row += 1

    if idx < len(RATES) - 1:
        tk.Frame(card, bg='#e6e0d5', height=1).grid(
            row=grid_row, column=0, columnspan=2, sticky='ew', pady=(4, 0)
        )
        grid_row += 1

def conv():
    num = entry.get().replace(',', '.').strip()
    try:
        rus = float(num)
        if rus < 0:
            raise ValueError
        label_err.config(text="")
        for code, (_, rate) in RATES.items():
            value_labels[code].config(text=f"{rus * rate:,.2f}".replace(',', ' '))
    except ValueError:
        label_err.config(text="Введите число!!")

button = tk.Button(
    root, text="Перевести",
    bg=COLOR_BTN, fg=COLOR_TEXT, activebackground=COLOR_BTN_HOVER,
    font=(STYLE_TEXT, 11, 'bold'), relief='flat', pady=8, cursor='hand2',
    command=conv
)
button.grid(row=4, column=0, sticky='ew')

root.mainloop()
