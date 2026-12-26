import tkinter
from tkinter import messagebox
root = tkinter.Tk()

root.geometry("500x500")
root.title("Data Form")
root.configure(background="#ff4242")

def onclick_submit():
    name = name_entry.get()
    email = email_entry.get()

    if name and email:
        messagebox.showinfo("Information", f"Name: {name}\nEmail: {email}")
    else:
        messagebox.showerror("Error", "Please fill in all fields")

name_lable = tkinter.Label(root, text="Enter Name")
name_lable.pack(anchor=tkinter.W, padx=10)

name_entry = tkinter.Entry(root)
name_entry.pack(anchor=tkinter.W, padx=10)

email_lable = tkinter.Label(root, text="Enter Email")
email_lable.pack(anchor=tkinter.W, padx=10)

email_entry = tkinter.Entry(root)
email_entry.pack(anchor=tkinter.W, padx=10)

submit_button = tkinter.Button(root, text="Submit" , command=onclick_submit)
submit_button.pack(anchor=tkinter.W, padx=10)


root.mainloop()