import tkinter as tk

# Function to handle button click
def press(key):
    global expression
    expression += str(key)
    equation.set(expression)

# Function to calculate result
def equalpress():
    try:
        global expression
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

# Function to clear the screen
def clear():
    global expression
    expression = ""
    equation.set("")

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")

expression = ""
equation = tk.StringVar()

# Entry display
entry = tk.Entry(
    root,
    textvariable=equation,
    font=("Arial", 18),
    bd=10,
    relief="ridge",
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=15)

# Frame for buttons
frame = tk.Frame(root)
frame.pack()

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

row = 0
col = 0

for button in buttons:
    if button == '=':
        tk.Button(
            frame, text=button, width=7, height=3,
            command=equalpress
        ).grid(row=row, column=col)
    else:
        tk.Button(
            frame, text=button, width=7, height=3,
            command=lambda x=button: press(x)
        ).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
tk.Button(root, text="C", width=30, height=2, command=clear).pack()

# Run application
root.mainloop()
