from tkinter import *
from tkinter import Toplevel, messagebox
from PIL import ImageTk, Image

root = Tk()
root.title("Denomination")
root.geometry("400x400")
root.configure(bg="lightblue")

# Load Image
upload_img = ImageTk.PhotoImage(Image.open("app_img.jpg"))
upload_upload_img = upload_img._PhotoImage__photo.zoom(1)
img = ImageTk.PhotoImage(upload_img)

label_img = Label(root, image=img, bg="lightblue")
label_img.place(x=150, y=20)

label1 = Label(root, text="Hey user welcome to denomination calculator",
               font=("Arial", 12), bg="lightblue")
label1.place(relx=0.5, y=340, anchor=CENTER)


def topwin():
    top = Toplevel()
    top.title("Calculator")
    top.geometry("400x400")
    top.configure(bg="white")

    Label(top, text="Enter Amount:", font=("Arial", 12)).pack(pady=10)

    entry = Entry(top, font=("Arial", 12))
    entry.pack(pady=5)

    def calculate():
        try:
            amount = int(entry.get())

            note5000 = amount // 5000
            amount %= 5000

            note1000 = amount // 1000
            amount %= 1000

            note500 = amount // 500
            amount %= 500

            note100 = amount // 100
            amount %= 100

            note50 = amount // 50
            amount %= 50

            result = f"""
5000 Notes: {note5000}
1000 Notes: {note1000}
500 Notes: {note500}
100 Notes: {note100}
50 Notes: {note50}
Remaining: {amount}
"""
            messagebox.showinfo("Result", result)

        except:
            messagebox.showerror("Error", "Please enter valid number")

    Button(top, text="Calculate", command=calculate).pack(pady=20)


def message():
    response = messagebox.askquestion(
        "Confirmation",
        "Do you want to calculate denomination?\nClick Yes to proceed"
    )

    if response == "yes":
        topwin()


Button(root, text="Start", command=message,
       font=("Arial", 12)).pack(pady=20)

root.mainloop()