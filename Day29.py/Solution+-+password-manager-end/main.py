from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import os

# Resolve all file paths relative to this script — works no matter where you run from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.txt")
LOGO_FILE = os.path.join(BASE_DIR, "logo.png")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = [
        'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
        'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
        'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
        'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
    ]
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = (
        [choice(letters) for _ in range(randint(8, 10))] +
        [choice(symbols) for _ in range(randint(2, 4))] +
        [choice(numbers) for _ in range(randint(2, 4))]
    )
    shuffle(password_list)
    password = "".join(password_list)

    # Bug fix: clear first so repeated clicks don't stack passwords
    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SEARCH PASSWORD ------------------------------- #

def find_password():
    website = website_entry.get().strip().lower()
    if not website:
        messagebox.showinfo(title="Oops", message="Please enter a website to search.")
        return

    if not os.path.exists(DATA_FILE):
        messagebox.showinfo(title="No Data", message="No password file found. Save a password first.")
        return

    with open(DATA_FILE, "r") as data_file:
        for line in data_file:
            parts = [p.strip() for p in line.split("|")]
            if len(parts) == 3 and parts[0].lower() == website:
                messagebox.showinfo(
                    title=parts[0],
                    message=f"Email: {parts[1]}\nPassword: {parts[2]}"
                )
                return

    messagebox.showinfo(title="Not Found", message=f"No details for '{website}' exist in the database.")


# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    website = website_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get()

    if not website or not password:
        messagebox.showinfo(
            title="Oops",
            message="Please make sure you haven't left any fields empty."
        )
        return

    is_ok = messagebox.askokcancel(
        title=website,
        message=f"These are the details entered:\nEmail: {email}\nPassword: {password}\n\nIs it ok to save?"
    )

    if is_ok:
        with open(DATA_FILE, "a") as data_file:
            data_file.write(f"{website} | {email} | {password}\n")
        website_entry.delete(0, END)
        password_entry.delete(0, END)
        website_entry.focus()


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200, highlightthickness=0)
logo_img = PhotoImage(file=LOGO_FILE)  # Bug fix: absolute path
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

# Labels
Label(text="Website:").grid(row=1, column=0, sticky="e", padx=(0, 5))
Label(text="Email/Username:").grid(row=2, column=0, sticky="e", padx=(0, 5))
Label(text="Password:").grid(row=3, column=0, sticky="e", padx=(0, 5))

# Entries
website_entry = Entry(width=24)
website_entry.grid(row=1, column=1)
website_entry.focus()

email_entry = Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(0, "angela@gmail.com")

password_entry = Entry(width=24)
password_entry.grid(row=3, column=1)

# Buttons
Button(text="Search", width=9, command=find_password).grid(row=1, column=2)
Button(text="Generate Password", command=generate_password).grid(row=3, column=2)
Button(text="Add", width=36, command=save).grid(row=4, column=1, columnspan=2, pady=(10, 0))

window.mainloop()