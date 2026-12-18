from tkinter import *
from time import *

window=Tk()
window.config(background="steelblue1")
window.title("Calendar widget")

string=strftime('%B %d, %Y')
time_lbl=Label(window,text=string,font=("Calibri",40,"bold"),bg="orange",fg="white")
time_lbl.after(1000,time)
time_lbl.pack(anchor="center")


window.mainloop()