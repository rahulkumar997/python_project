# from tkinter import *
# import tkinter
# import requests
# import os

# def get_quote():
#     pass
#     #Write your code here.
#     response = requests.get(url="https://api.kanye.rest")
#     response.raise_for_status()
#     data = response.json()
#     quote = data["quote"]
#     # print(data)
#     canvas.itemconfig(quote_text, text=quote)



# window = Tk()
# window.title("Kanye Says...")
# window.config(padx=50, pady=50)

# canvas = Canvas(width=300, height=414)
# background_img = PhotoImage(file="background.png")
# canvas.create_image(150, 207, image=background_img)
# quote_text = canvas.create_text(150, 207, text="Kanye Quote Goes HERE", width=250, font=("Arial", 30, "bold"), fill="white")
# canvas.grid(row=0, column=0)

# kanye_img = PhotoImage(file="kanye.png")
# kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote)
# kanye_button.grid(row=1, column=0)



# window.mainloop()

from tkinter import *
import requests
import os

# ---------------------------- GET QUOTE ------------------------------- #
def get_quote():
    try:
        response = requests.get(
            "https://api.kanye.rest",
            timeout=5
        )
        response.raise_for_status()

        quote = response.json()["quote"]

        canvas.itemconfig(quote_text, text=quote)

    except Exception as e:
        canvas.itemconfig(
            quote_text,
            text="Could not fetch quote."
        )
        print("Error:", e)


# ---------------------------- WINDOW ------------------------------- #
window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)

# Get the directory containing this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------------------------- CANVAS ------------------------------- #
canvas = Canvas(width=300, height=414, highlightthickness=0)

background_img = PhotoImage(
    file=os.path.join(BASE_DIR, "background.png")
)

canvas.create_image(150, 207, image=background_img)

quote_text = canvas.create_text(
    150,
    207,
    text="Click Kanye!",
    width=250,
    font=("Arial", 20, "bold"),
    fill="white"
)

canvas.grid(row=0, column=0)

# ---------------------------- BUTTON ------------------------------- #
kanye_img = PhotoImage(
    file=os.path.join(BASE_DIR, "kanye.png")
)

kanye_button = Button(
    image=kanye_img,
    highlightthickness=0,
    borderwidth=0,
    command=get_quote
)

kanye_button.grid(row=1, column=0)

window.mainloop()