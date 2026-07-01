# Проект: угадай цвет светофораg

import tkinter as tk
from tkinter import *

window = Tk()


def print_text():
    result = vvod1.get()
    if result.lower() == "красный":
        svetofor_result.config(text="стоп")

    if result.lower() == "зеленый":
        svetofor_result.config(text="идите")

    if result.lower() == "желтый":
        svetofor_result.config(text="подождите")


window.geometry("600x400")
window.title('Светофор.')

svetofor = tk.Label(window, text='Введите цвет светофора:', width=50, height=3)
svetofor.pack(pady=10)

vvod1 = Entry(window, width=50)
vvod1.pack()

button1 = tk.Button(window, text="Проверить", command=print_text)
button1.pack(pady=10)

svetofor_result = tk.Label(window, text=' ', width=50, height=3)
svetofor_result.pack(pady=10)
