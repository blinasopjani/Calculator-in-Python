import tkinter
import math

# Button layout
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

# Colors
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

# Variables
A = None
operator = None
waiting_for_new_number = False

# Helper functions
def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def clear_all():
    global A, operator, waiting_for_new_number
    A = None
    operator = None
    waiting_for_new_number = False
    label["text"] = "0"

# Button click logic
def button_clicked(value):
    global A, operator, waiting_for_new_number, label

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                try:
                    numA = float(A)
                    numB = float(B)
                    if operator == "+":
                        result = numA + numB
                    elif operator == "-":
                        result = numA - numB
                    elif operator == "×":
                        result = numA * numB
                    elif operator == "÷":
                        result = numA / numB
                    label["text"] = remove_zero_decimal(result)
                except:
                    label["text"] = "Error"
                A = None
                operator = None
                waiting_for_new_number = True
        else:  # "+", "-", "×", "÷"
            if operator is None:
                A = label["text"]
            else:
                try:
                    numA = float(A)
                    numB = float(label["text"])
                    if operator == "+":
                        A = remove_zero_decimal(numA + numB)
                    elif operator == "-":
                        A = remove_zero_decimal(numA - numB)
                    elif operator == "×":
                        A = remove_zero_decimal(numA * numB)
                    elif operator == "÷":
                        A = remove_zero_decimal(numA / numB)
                    label["text"] = A
                except:
                    label["text"] = "Error"
                    A = None
            operator = value
            waiting_for_new_number = True

    elif value in top_symbols:
        if value == "AC":
            clear_all()
        elif value == "+/-":
            try:
                result = float(label["text"]) * -1
                label["text"] = remove_zero_decimal(result)
            except:
                label["text"] = "Error"
        elif value == "%":
            try:
                result = float(label["text"]) / 100
                label["text"] = remove_zero_decimal(result)
            except:
                label["text"] = "Error"

    elif value == "√":
        try:
            result = math.sqrt(float(label["text"]))
            label["text"] = remove_zero_decimal(result)
            waiting_for_new_number = True
        except:
            label["text"] = "Error"

    else:
        if waiting_for_new_number:
            label["text"] = ""
            waiting_for_new_number = False

        if value == ".":
            if "." not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

# GUI setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_black,foreground=color_white, anchor="e", width=4)
label.grid(row=0, column=0, columnspan=4, sticky="we")

# Create buttons
for row in range(len(button_values)):
    for column in range(len(button_values[0])):
        value = button_values[row][column]
        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=4, height=1,
                                command=lambda value=value: button_clicked(value))
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)
        button.grid(row=row+1, column=column)

frame.pack()

# Center the window
window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()
