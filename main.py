import tkinter as tk

import pandas
from pandas.io.sas.sas_constants import column_label_length_length
from functools import partial

from analysis_window import open_analysis_window

# Настройка tkinter окна
# ---------------------------------------------------------------------
WIDTH = 600
HEIGHT = 250

window = tk.Tk()
window.title("Main")

# Задаем размеры main окна
window.geometry(f"{WIDTH}x{HEIGHT}")
window.config(bg="black")
# ---------------------------------------------------------------------





# Functions
# ------------------------------------------------------------------------------------------------
# ИЩЕТ ФАЙЛ
def search_file_cvs():
    text_input_path_field = input_path_field.get()
    result = search_file(text_input_path_field)
    if not result:
        label_ERROR.config(text="File not found or corrupted")
        label_ERROR.place(x=165,y=200)

# ДЛЯ СОЗДАНИЯ РАЗДЕЛИТЕЛЕЙ ЗАПИСЕЙ В СТОЛБЦЕ
# ---------------------------------------------------------------------
def separator_make(length: int):
    return "-"*length
# ---------------------------------------------------------------------


# ОТКРЫВАЕТ ОКНО С ИНФОРМАЦИЕЙ ФАЙЛА
# ---------------------------------------------------------------------
def info_window(svs_file):
    info_window  = tk.Toplevel(window)
    info_window.title("Info")
    info_window.geometry(f"{WIDTH}x{HEIGHT+100}")
    info_window.config(bg="black")

    x = 100 # НАЧАЛЬНОЕ РАСПОЛОЖЕНИЕ LABEL ПО X
    y = 100 # НАЧАЛЬНОЕ РАПСОЛОЖЕНИЕ LABEL ПО Y

    # КОЛ-ВО СТОЛБЦОВ
    quantity_of_columns = len(svs_file.iloc[0].tolist())

    column_label_list = []

    for i in range(quantity_of_columns):
        column = svs_file.iloc[:,i]
        parts = []


        parts.append(str(svs_file.iloc[:,i].name)+"\n")
        for element in column:
            parts.append(str(element)+"\n")

        column_str = "\n".join(parts)
        column_label_list.append(column_str)

    for i in range(len(column_label_list)):
        label_info = tk.Label(info_window,text=column_label_list[i])
        label_info.place(x=x,y=y)

        info_window.update_idletasks()

        x+=label_info.winfo_width()

    button_open_filter_analysis_window = tk.Button(info_window,text="Analise",command=partial(open_analysis_window,svs_file,window))
    button_open_filter_analysis_window.place(x=100, y=250)
# ---------------------------------------------------------------------

# C:\Users\Жантик\Desktop\test.cvs

# НАХОДИТ ФАЙЛ И ВЫЗЫВАЕТ ФУНКЦИЮ ОТКРЫТИЯ НОВОГО ОКНА
def search_file(file_path: str):
    try:
        svs_file = pandas.read_csv(file_path)
    except FileNotFoundError:
        return False


    if svs_file.empty:
        return False

    info_window(svs_file)

    return True

# ------------------------------------------------------------------------------------------------





# ПРОСТО LABEL
# ---------------------------------------------------------------------
label_path = tk.Label(window, text="Please provide the path to your cvs file! The file must not be empty and the format must be cvs.")
label_path.place(x=50,y=int(HEIGHT/10))
# ---------------------------------------------------------------------

window.update_idletasks()

# ИНПУТ ПОЛЕ ДЛЯ PATH CVS ФАЙЛА
# ---------------------------------------------------------------------
text_input_path_field= tk.StringVar()
input_path_field = tk.Entry(window, textvariable=text_input_path_field, width=30)
input_path_field.place(x=200,y=100)
# ---------------------------------------------------------------------

window.update_idletasks()

# КНОПКА ДЛЯ СОХРАНЕНИЯ PATH К CVS ФАЙЛУ
# ---------------------------------------------------------------------
button_save_path = tk.Button(window,text="search",command=search_file_cvs)
button_save_path.place(x=270,y=150)
# ---------------------------------------------------------------------

# ERROR LABLE
# ---------------------------------------------------------------------
label_ERROR = tk.Label(window, text="")
#label_ERROR.place(x=165,y=200)
# ---------------------------------------------------------------------

# ---------------------------------------------------------------------
# Запуск главного цикла приложения
window.mainloop()
# ---------------------------------------------------------------------