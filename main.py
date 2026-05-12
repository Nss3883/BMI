from tkinter import *

window = Tk()
window.title("BMI")
window.minsize(250, 300)

mass_label = Label(text="Enter Your Weight (kg)")
mass_label.place(relx=0.5, rely=0.05, anchor=CENTER)

mass_entry = Entry(width=20)
mass_entry.place(relx=0.5, rely=0.15, anchor=CENTER)

height_label = Label(text="Enter Your Height (cm)")
height_label.place(relx=0.5, rely=0.25, anchor=CENTER)

height_entry = Entry(width=20)
height_entry.place(relx=0.5, rely=0.35, anchor=CENTER)

mass_input = 0
height_input = 0

try:
    def click_button():
        global mass_input
        global height_input
        mass_input = int(mass_entry.get())
        height_input = int(height_entry.get())
        mass_entry.delete(0, END)
        height_entry.delete(0, END)
        calculate()

    calculate_button = Button(text="Calculate", command=click_button)
    calculate_button.place(relx=0.5, rely=0.45, anchor=CENTER)

    output = f""

    def calculate():
        global output
        condition = ""
        denominator = (height_input/100)**2
        bmi = mass_input/denominator
        if bmi < 16:
            condition = "severe thinness"
        elif 16 <= bmi < 17:
            condition = "moderate thinness"
        elif 17 <= bmi < 18.5:
            condition = "mild thinness"
        elif 18.5 <= bmi < 25:
            condition = "normal"
        elif 25 <= bmi < 30:
            condition = "overweight"
        elif 30 <= bmi < 35:
            condition = "obese class 1"
        elif 35 <= bmi < 40:
            condition = "obese class 2"
        elif 40 <= bmi:
            condition = "obese class 3"
        output = f"Your BMI is {bmi:.2f} and you are {condition}"

except:
    result_label = Label()
    result_label.place(relx=0.5, rely=0.55, anchor=CENTER)

    result_text = ""

    def result():
        global result_text
        if type(mass_input) != int:
            result_text = "Please enter a number"
        elif type(height_input) != int:
            result_text = "Please enter a number"
        elif mass_input == 0 or height_input == 0:
            result_text = "Please fill all fields"
        else:
            result_text = output

window.mainloop()