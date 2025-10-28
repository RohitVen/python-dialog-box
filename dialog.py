from tkinter import filedialog, Tk

root = Tk()
root.filename =  filedialog.askdirectory(initialdir = "/",title = "Select folder")

# will print the folder selected
print (root.filename) 

