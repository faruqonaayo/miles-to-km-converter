from tkinter import *

window = Tk()
window.title("Miles to KM Converter")
window.minsize(width=250, height=200)
window.resizable(width=False, height=False)
window.config(padx=50, pady=50)

app_main_title = Label(window, text="Start Converting", font=("Arial", 20, "bold"), padx=10, pady=10)
app_main_title.grid(row=0, column=1)

user_input = Entry()
user_input.grid(row=1, column=1)

miles_label = Label(text="Miles")
miles_label.grid(row=1, column=2)

calculation_result = Label(text="0")
calculation_result.grid(row=2, column=1)

is_equal_to = Label(text="Is equal to")
is_equal_to.grid(row=2, column=0)

km = Label(text="Km")
km.grid(row=2, column=2)

def miles_to_km():
    miles = float(user_input.get())
    kilometers = miles * 1.609
    calculation_result.config(text=f"{round(kilometers, 2)}")

calculation_button = Button(text="Calculate", command=miles_to_km)
calculation_button.grid(row=3, column=1)


window.mainloop()