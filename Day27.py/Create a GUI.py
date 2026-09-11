# import tkinter
# # from tkinter import Tkinter
# # from tkinter import *
# window = tkinter.Tk()
# # set the title 
# window.title("My first GUI")
# window.Tk()
# # set the size
# window.minsize(width=500, height=600)
# # set the label
# my_label = tkinter.Label(text = "I am label",font= ("Arial",24,"bold"))
# my_label.config(text= "New Text")
# my_label.pack()
# # create a new method
# def button_clicked():
#     print("I got clicked")
#     my_label.config(text= "Button got clicked")
#     new_text = input.get()
# button = Button(text= "Click me", command = button_clicked)
# button.pack()
# # The line `input = Entry(width= 10)` is creating an Entry widget in the tkinter GUI window with a
# # width of 10 characters. This widget allows the user to input text or data into the GUI interface.
# # The `input` variable is assigned to this Entry widget, which can be used to retrieve the text
# # entered by the user using the `get()` method.
# input = Entry(width= 10)
# input.pack()
# print(input.get())
# window.mainloop()
import tkinter

# Create window
window = tkinter.Tk()

# Set title
window.title("My First GUI")

# Set minimum size
window.minsize(width=500, height=600)
window.config(padx= 20, pady= 20)

# Create label
my_label = tkinter.Label(
    text="I am Label",
    font=("Arial", 24, "bold")
)

my_label.config(text="New Text")
my_label.pack()

# Button click function
def button_clicked():
    print("I got clicked")

    # Get text from entry
    new_text = input.get()

    # Update label text
    my_label.config(text=new_text)

# Create button
button = tkinter.Button(
    text="Click Me",
    command=button_clicked
)

button.pack()

# Create entry box
input = tkinter.Entry(width=10)
input.pack()

# Run GUI
window.mainloop()