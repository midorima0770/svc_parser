import tkinter as tk

def open_analysis_window(svs_file,parent):

    WIDTH = 500
    HEIGHT = 250

    analysis_window = tk.Toplevel(parent)
    analysis_window.title("Analysis window")
    analysis_window.geometry(f"{WIDTH}x{HEIGHT}")
    analysis_window.config(bg="black")

    numeric_df = svs_file.select_dtypes(include="number")
    stats = numeric_df.agg(["min", "max", "mean"])

    label = tk.Label(analysis_window,text=stats)
    label.place(x=100,y=100)