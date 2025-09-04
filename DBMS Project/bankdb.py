from tkinter import *
import db_connect  # Make sure this imports the db_connect.py file where the database connection is defined

def main_window():
    # Create the main window
    win = Tk()
    win.title("Bank Management System")  # Set window title
    win.geometry("400x300")  # Set window size

    # Add a label to display "Welcome to Bank"
    Label(win, text="Welcome to Bank", font=("Arial", 16)).pack(pady=20)

    # Button to open the 'Create Account' window
    Button(win, text="Create Account", command=create_account).pack(pady=5)

    # Button to exit the program
    Button(win, text="Exit", command=win.quit).pack(pady=5)

    # This is crucial to make the window appear and keep it running
    win.mainloop()

def create_account():
    # Create a new window for account creation
    win = Tk()
    win.title("Create Account")
    win.geometry("400x400")

    # Label
    Label(win, text="Enter Details").pack()

    # Variables to store input
    name_var = StringVar()
    age_var = StringVar()
    gender_var = StringVar()
    phone_var = StringVar()
    balance_var = StringVar()

    # Entry fields for account details
    Entry(win, textvariable=name_var, width=30).pack()
    Entry(win, textvariable=age_var, width=30).pack()
    Entry(win, textvariable=gender_var, width=30).pack()
    Entry(win, textvariable=phone_var, width=30).pack()
    Entry(win, textvariable=balance_var, width=30).pack()

    # Function to save data to the database
    def save_data():
        conn = db_connect.connect()  # Establish connection to MySQL
        cursor = conn.cursor()

        # Insert data into the database
        cursor.execute("INSERT INTO accounts (name, age, gender, phone, balance) VALUES (%s, %s, %s, %s, %s)",
                       (name_var.get(), age_var.get(), gender_var.get(), phone_var.get(), balance_var.get()))

        # Commit changes and close the connection
        conn.commit()
        conn.close()

        # Close the create account window
        win.destroy()

    # Button to submit the account details
    Button(win, text="Submit", command=save_data).pack()

# Run the main window
main_window()
