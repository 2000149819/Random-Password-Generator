import random
import string
from tkinter import *

def generate_password():
    try:
        # Get length from the length_entry widget
        pwd_length = int(length_entry.get())
        
        chars = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(chars) for i in range(pwd_length))
        
        # Display the result
        result_entry.delete(0, END)
        result_entry.insert(0, password)
        error_label.config(text="") # Clear any previous errors
    except ValueError:
        error_label.config(text="Please enter a valid number", fg="red")

window = Tk()
window.title("Password Generator")
window.geometry("400x300")

# --- UI Elements ---

Label(text="Enter Password Length:").pack(pady=5)
length_entry = Entry(window, justify='center')
length_entry.insert(0, "12") # Default length
length_entry.pack()

button = Button(text="Generate Password", command=generate_password, bg="black", fg="white")
button.pack(pady=10)

Label(text="Your Password:").pack()
result_entry = Entry(justify='center', font=("Courier", 14), width=30)
result_entry.pack(pady=5)

error_label = Label(text="")
error_label.pack()

window.mainloop()
