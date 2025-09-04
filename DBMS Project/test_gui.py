from tkinter import *

def test_window():
    # Create the window
    win = Tk()
    win.title("Test Window")
    win.geometry("300x200")

    # Add a label inside the window
    Label(win, text="Hello, Tkinter!").pack(pady=50)

    # Start the Tkinter event loop
    win.mainloop()

# Call the function to display the test window
test_window()
