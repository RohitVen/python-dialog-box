from tkinter import filedialog, Button
from tkinter import *

root = Tk()
root.filename =  filedialog.askdirectory(initialdir = "/",title = "Select folder")

# will print the folder selected
print (root.filename) 

