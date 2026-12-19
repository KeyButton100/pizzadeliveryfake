from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
root=Tk()
root.geometry("800x600")
root.configure()
root.title("Pizza Place Delivery")
root.resizable(False, False)

def placeorder():
    p=pizzas.get()
    q=quantity.get()
    b=base.get()
    s=size.get()
    print(p, q, b, s)
    list=[]
    if olives.get():
        list.append("Olives")
    if mushrooms.get():
        list.append("Mushrooms")
    if pepperoni.get():
        list.append("Pepperoni")
    if sausage.get():
        list.append("Sausage")
    if fish.get():
            list.append("Fish")
    if pineapple.get():
            list.append("Pineapple")
Label(root, text="Pizza Delivery").grid(row=0, column=3, padx=10, pady=10)
Label(root, text="Select Pizza Type").grid(row=1, column=0, padx=10, pady=10)
listp=["Pepperoni", "Cheese", "Hawaiian"]
pizzas=Combobox(root, values=listp)
pizzas.grid(row=1, column=2, padx=10, pady=10)
pizzas.current(0)
Label(root, text="Pizza Quantity").grid(row=2, column=0, padx=20, pady=10)
quantity=Spinbox(root, from_=0, to=60, state="readonly")
quantity.grid(row=2, column=2, padx=20, pady=20)
Label(root, text="Select the Base").grid(row=3, column=0, padx=20, pady=10)
listb=["Bread", "Sour Dough",  "Thin Crust", "Salt Bread"]
base=Combobox(root, values=listb)
base.grid(row=3, column=2, padx=10, pady=10)
base.current(0)
Label(root, text="Size of Pizza").grid(row=4, column=0, padx=10, pady=10, sticky="e")
size=StringVar(value="s")
Radiobutton(root, text="S", variable=size, value="s").grid(row=5, column=0, padx=10, pady=10)
Radiobutton(root, text="M", variable=size, value="m").grid(row=6, column=0, padx=10, pady=10)
Radiobutton(root, text="L", variable=size, value="l").grid(row=7, column=0, padx=10, pady=10)
Label(root, text=" ").grid(row=0, column=3, padx=30)
Label(root, text="Toppings").grid(row=1, column=4, padx=10)
olives=BooleanVar()
mushrooms=BooleanVar()
pepperoni=BooleanVar()
sausage=BooleanVar()
fish=BooleanVar()
pineapple=BooleanVar()
Checkbutton(root, variable=olives, text="Olives         ").grid(row=2, column=4, padx=10)
Checkbutton(root, variable=mushrooms, text="Mushrooms ").grid(row=3, column=4, padx=10)
Checkbutton(root, variable=pepperoni, text="Pepperoni   ").grid(row=4, column=4, padx=10)
Checkbutton(root, variable=sausage, text="Sausage       ").grid(row=5, column=4, padx=10)
Checkbutton(root, variable=fish, text="Fish              ").grid(row=6, column=4, padx=10)
Checkbutton(root, variable=pineapple, text="Pineapple    ").grid(row=7, column=4, padx=10)
Button(root, text="Order Now", width=30, command=placeorder).grid(row=8, column=3, pady=30)
root.mainloop()