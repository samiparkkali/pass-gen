import json
import random
import string
from pathlib import Path
from tkinter import *
from tkinter import messagebox

import pyperclip

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.json"
LOGO_FILE = BASE_DIR / "logo.png"

LETTERS = string.ascii_letters
NUMBERS = string.digits
SYMBOLS = "!#$%&()*+"

NR_LETTERS_RANGE = (8, 10)
NR_SYMBOLS_RANGE = (2, 4)
NR_NUMBERS_RANGE = (2, 4)


# --------------------------------------- PASSWORD -------------------------------------------

def generate_password() -> str:
    password_list = (
        [random.choice(LETTERS) for _ in range(random.randint(*NR_LETTERS_RANGE))]
        + [random.choice(SYMBOLS) for _ in range(random.randint(*NR_SYMBOLS_RANGE))]
        + [random.choice(NUMBERS) for _ in range(random.randint(*NR_NUMBERS_RANGE))]
    )
    random.shuffle(password_list)
    return "".join(password_list)


def generate_pass():
    password = generate_password()
    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# --------------------------------------- DATA ---------------------------------------------

def load_data() -> dict:
    try:
        with open(DATA_FILE, "r") as data_file:
            return json.load(data_file)
    except FileNotFoundError:
        return {}


def save_data(data: dict) -> None:
    with open(DATA_FILE, "w") as data_file:
        json.dump(data, data_file, indent=4)


def add_function():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if not website or not email or not password:
        messagebox.showerror(title="Oops", message="You should fill out all the fields!")
        return

    data = load_data()
    data[website] = {"email": email, "password": password}
    save_data(data)

    website_entry.delete(0, END)
    password_entry.delete(0, END)


def search_password():
    website = website_entry.get()
    if not website:
        messagebox.showerror(title="Missing website", message="Enter a website to search for.")
        return

    data = load_data()
    entry = data.get(website)
    if entry is None:
        messagebox.showerror(title="Not found", message=f"No details saved for '{website}'.")
        return

    messagebox.showinfo(title=website, message=f"Email: {entry['email']}\nPassword: {entry['password']}")


# ----------------------------------------- GUI ------------------------------------------------

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50, bg="white")

canvas = Canvas(width=200, height=200, bg="white", highlightthickness=0)
password_img = PhotoImage(file=str(LOGO_FILE))
canvas.create_image(100, 100, image=password_img)
canvas.grid(row=0, column=1)

website_label = Label(text="Website", bg="white")
website_label.grid(row=1, column=0)
website_entry = Entry(width=53)
website_entry.grid(row=1, column=1, columnspan=2)
website_entry.focus()

email_label = Label(text="Email/Username:", bg="white")
email_label.grid(row=2, column=0)
email_entry = Entry(width=53)
email_entry.grid(row=2, column=1, columnspan=2)

password_label = Label(text="Password", bg="white")
password_label.grid(row=3, column=0)
password_entry = Entry(width=35)
password_entry.grid(row=3, column=1)

generate_button = Button(text="Generate Password", bg="lightblue", command=generate_pass)
generate_button.grid(row=3, column=2)

search_button = Button(text="Search", bg="red", width=13, command=search_password)
search_button.grid(column=2, row=1)

add_button = Button(text="Add", bg="white", width=45, command=add_function)
add_button.grid(column=1, row=4, columnspan=2)

window.mainloop()
