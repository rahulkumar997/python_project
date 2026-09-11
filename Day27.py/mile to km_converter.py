# from tkinter import *
# # create a function or method
# def miles_to_km():
#     miles = float(miles_input.get())
#     km = miles * 1.609
#     kilometer_result_label.config(text= f"{km}")
# window = Tk()
# window.title("This is Mile to KM converter System")
# miles_input = Entry(width=7)
# miles_label = Label(text = "Miles")
# miles_label.grid(column= 1, row=0 )

# is_equal_label = Label(text="is equal to")
# is_equal_label.grid(column=2  , row=0 )

# kilometer_result_label = Label(text="0")
# kilometer_result_label.grid(column=0  , row=1 )

# kilometer_label = Label(text= "KM")
# kilometer_label.grid(column=1 , row=1)

# calculate_button = Button(text="Calculate", command= miles_to_km)
# calculate_button.grid(column=1 , row=2)
# window.mainloop()

from tkinter import *

# Function to convert miles to km
def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.609
    kilometer_result_label.config(text=f"{km:.2f}")

# Create window
window = Tk()
window.title("Miles to KM Converter")
window.minsize(width= 600, height= 500)
# window.pack("center")

# Entry widget
miles_input = Entry(width=20)
miles_input.grid(column=1, row=0)

# Miles label
miles_label = Label(text="Miles")
miles_label.grid(column=2, row=0)

# Equal label
is_equal_label = Label(text="is equal to")
is_equal_label.grid(column=0, row=1)

# Result label
kilometer_result_label = Label(text="0")
kilometer_result_label.grid(column=1, row=1)

# KM label
kilometer_label = Label(text="KM")
kilometer_label.grid(column=2, row=1)

# Button
calculate_button = Button(
    text="Calculate",
    command=miles_to_km
)
calculate_button.grid(column=1, row=2)

window.mainloop()