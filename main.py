import tkinter as tk
from tkinter import messagebox
import requests
import json
import os

FILENAME = "favorites.json"

def load_favorites():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_favorites(data):
    with open(FILENAME, "w") as f:
        json.dump(data, f, indent=4)

def search_user():
    username = entry.get()

    if not username:
        messagebox.showerror("Ошибка", "Поле не должно быть пустым!")
        return

    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    listbox.delete(0, tk.END)

    if response.status_code == 200:
        user = response.json()
        listbox.insert(tk.END, user["login"])
    else:
        messagebox.showerror("Ошибка", "Пользователь не найден")

def add_to_favorites():
    selected = listbox.get(tk.ACTIVE)

    if not selected:
        return

    favorites = load_favorites()

    if selected not in favorites:
        favorites.append(selected)
        save_favorites(favorites)
        messagebox.showinfo("OK", "Добавлено в избранное")

root = tk.Tk()
root.title("GitHub User Finder")

entry = tk.Entry(root)
entry.pack()

btn_search = tk.Button(root, text="Найти", command=search_user)
btn_search.pack()

listbox = tk.Listbox(root)
listbox.pack()

btn_fav = tk.Button(root, text="В избранное", command=add_to_favorites)
btn_fav.pack()

root.mainloop()
