from tkinter import *
from tkinter.ttk import *
root=Tk()
root.geometry("800x600")
root.configure()
root.title("Pizza Place Delivery")
root.resizable(False, False)
Label(root, text="Pizza Delivery").grid(row=0, column=2, padx=10, pady=10)
Label(root, text="Select Pizza").grid(row=1, column=0, padx=20, pady=10)

root.mainloop()