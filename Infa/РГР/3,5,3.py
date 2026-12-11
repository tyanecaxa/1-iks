import tkinter as tk

FONT = 'Segoe UI'

COLOR_BG = '#f8fafc'          # Фон окна
COLOR_WHITE = '#ffffff'       # Фон полей ввода, списка и белый текст кнопок
COLOR_TEXT = '#1e293b'        # Основной тёмный текст
COLOR_MUTED = '#64748b'       # Приглушённый серый текст (подписи)

COLOR_BLUE = '#1d4ed8'        # Синий (кнопка "Добавить" и акцент выделения)
COLOR_BLUE_LIGHT = '#dbeafe'  # Светло-синий фон выделенной строки
COLOR_GREEN = '#16a34a'       # Зелёный (кнопка "Продать")
COLOR_RED = '#dc2626'         # Красный (кнопка "Удалить" и текст ошибок)

books = {}

wind = tk.Tk()
wind.geometry("460x450")
wind.title("Книжный магазин")
wind.configure(bg=COLOR_BG, padx=20, pady=15)

# Блок ввода
frame = tk.Frame(wind, bg=COLOR_BG)
frame.pack(fill='x', pady=(0, 10))

f1 = tk.Frame(frame, bg=COLOR_BG)
f1.pack(side='left', fill='x', expand=True, padx=(0, 8))
tk.Label(f1, text="Название", bg=COLOR_BG, fg=COLOR_MUTED, font=(FONT, 9)).pack(anchor='w')
name_entry = tk.Entry(f1, bg=COLOR_WHITE, fg=COLOR_TEXT, font=(FONT, 11), relief='solid', bd=1)
name_entry.pack(fill='x', ipady=4)

f2 = tk.Frame(frame, bg=COLOR_BG)
f2.pack(side='left', fill='x', expand=True)
tk.Label(f2, text="Автор", bg=COLOR_BG, fg=COLOR_MUTED, font=(FONT, 9)).pack(anchor='w')
author_entry = tk.Entry(f2, bg=COLOR_WHITE, fg=COLOR_TEXT, font=(FONT, 11), relief='solid', bd=1)
author_entry.pack(fill='x', ipady=4)

# Метка для подсказок и ошибок
status_label = tk.Label(wind, text="", bg=COLOR_BG, fg=COLOR_RED, font=(FONT, 9))
status_label.pack(anchor='w')

book_keys = []

def update_listbox():
    listbox.delete(0, tk.END)
    book_keys.clear()
    for (title, author), count in books.items():
        book_keys.append((title, author))
        listbox.insert(tk.END, f" {title} ({author})  —  [{count} шт.]")

def add_book(event=None):
    title = name_entry.get().strip()
    author = author_entry.get().strip()

    if not title or not author:
        status_label.config(text="Введите и название, и автора книги!")
        return

    status_label.config(text="")
    key = (title, author)
    books[key] = books.get(key, 0) + 1

    name_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)
    name_entry.focus()
    update_listbox()

def sell_book():
    selected = listbox.curselection()
    if not selected:
        status_label.config(text="Выберите книгу из списка для продажи!")
        return

    status_label.config(text="")
    idx = selected[0]
    key = book_keys[idx]

    if books[key] > 1:
        books[key] -= 1
    else:
        del books[key]

    update_listbox()
    if key in book_keys:
        new_idx = book_keys.index(key)
        listbox.selection_set(new_idx)

def delete_book():
    selected = listbox.curselection()
    if not selected:
        status_label.config(text="Выберите книгу из списка для удаления!")
        return

    status_label.config(text="")
    idx = selected[0]
    key = book_keys[idx]
    del books[key]
    update_listbox()

# Кнопка "Добавить книгу"
add_btn = tk.Button(
    wind, text="Добавить книгу",
    bg=COLOR_BLUE, fg=COLOR_WHITE,
    activebackground=COLOR_BLUE, activeforeground=COLOR_WHITE,
    font=(FONT, 11, 'bold'), relief='flat', cursor='hand2', pady=6,
    command=add_book
)
add_btn.pack(fill='x', pady=(4, 14))

# Блок списка товаров
tk.Label(wind, text="Список товаров:", 
         bg=COLOR_BG, fg=COLOR_TEXT, font=(FONT, 10, 'bold')).pack(anchor='w', pady=(0, 6))

listbox = tk.Listbox(
    wind, height=7, font=(FONT, 10),
    bg=COLOR_WHITE, fg=COLOR_TEXT,
    selectbackground=COLOR_BLUE_LIGHT, selectforeground=COLOR_BLUE,
    relief='solid', bd=1, activestyle='none'
)
listbox.pack(fill='both', expand=True, pady=(0, 14))

# Нижние кнопки: "Продать выбранную" и "Удалить из каталога"
bottom_frame = tk.Frame(wind, bg=COLOR_BG)
bottom_frame.pack(fill='x')

sell_btn = tk.Button(
    bottom_frame, text="Продать выбранную",
    bg=COLOR_GREEN, fg=COLOR_WHITE,
    activebackground=COLOR_GREEN, activeforeground=COLOR_WHITE,
    font=(FONT, 10, 'bold'), relief='flat', cursor='hand2', pady=7,
    command=sell_book
)
sell_btn.pack(side='left', fill='x', expand=True, padx=(0, 6))

del_btn = tk.Button(
    bottom_frame, text="Удалить из каталога",
    bg=COLOR_RED, fg=COLOR_WHITE,
    activebackground=COLOR_RED, activeforeground=COLOR_WHITE,
    font=(FONT, 10, 'bold'), relief='flat', cursor='hand2', pady=7,
    command=delete_book
)
del_btn.pack(side='left', fill='x', expand=True, padx=(6, 0))

author_entry.bind("<Return>", add_book)

update_listbox()
wind.mainloop()

