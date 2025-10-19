import tkinter as tk

# Function to calculate the tip and total
def calculate_tip():
    try:
        # Get the values from the user input
        bill_amount = float(bill_entry.get())
        tip_percentage = float(tip_percentage_entry.get())
        
        # Calculate the tip and total
        tip_amount = (tip_percentage / 100) * bill_amount
        total_amount = bill_amount + tip_amount
        
        # Display the results
        tip_label.config(text=f"Tip Amount: ${tip_amount:.2f}")
        total_label.config(text=f"Total Amount: ${total_amount:.2f}")
    
    except ValueError:
        # If the user inputs invalid data
        tip_label.config(text="Invalid input! Please enter valid numbers.")
        total_label.config(text="")

# Creating the main window
root = tk.Tk()
root.title("Tip Calculator")

# Creating labels and entries
bill_label = tk.Label(root, text="Enter Bill Amount ($):")
bill_label.grid(row=0, column=0, padx=10, pady=5)

bill_entry = tk.Entry(root)
bill_entry.grid(row=0, column=1, padx=10, pady=5)

tip_percentage_label = tk.Label(root, text="Enter Tip Percentage (%):")
tip_percentage_label.grid(row=1, column=0, padx=10, pady=5)

tip_percentage_entry = tk.Entry(root)
tip_percentage_entry.grid(row=1, column=1, padx=10, pady=5)

# Button to calculate the tip
calculate_button = tk.Button(root, text="Calculate", command=calculate_tip)
calculate_button.grid(row=2, column=0, columnspan=2, pady=10)

# Labels to display the results
tip_label = tk.Label(root, text="Tip Amount: $0.00")
tip_label.grid(row=3, column=0, columnspan=2, pady=5)

total_label = tk.Label(root, text="Total Amount: $0.00")
total_label.grid(row=4, column=0, columnspan=2, pady=5)

# Run the Tkinter event loop
root.mainloop()import tkinter as tk

# Function to calculate the tip and total
def calculate_tip():
    try:
        # Get the values from the user input
        bill_amount = float(bill_entry.get())
        tip_percentage = float(tip_percentage_entry.get())
        
        # Calculate the tip and total
        tip_amount = (tip_percentage / 100) * bill_amount
        total_amount = bill_amount + tip_amount
        
        # Display the results
        tip_label.config(text=f"Tip Amount: ${tip_amount:.2f}")
        total_label.config(text=f"Total Amount: ${total_amount:.2f}")
    
    except ValueError:
        # If the user inputs invalid data
        tip_label.config(text="Invalid input! Please enter valid numbers.")
        total_label.config(text="")

# Creating the main window
root = tk.Tk()
root.title("Tip Calculator")

# Creating labels and entries
bill_label = tk.Label(root, text="Enter Bill Amount ($):")
bill_label.grid(row=0, column=0, padx=10, pady=5)

bill_entry = tk.Entry(root)
bill_entry.grid(row=0, column=1, padx=10, pady=5)

tip_percentage_label = tk.Label(root, text="Enter Tip Percentage (%):")
tip_percentage_label.grid(row=1, column=0, padx=10, pady=5)

tip_percentage_entry = tk.Entry(root)
tip_percentage_entry.grid(row=1, column=1, padx=10, pady=5)

# Button to calculate the tip
calculate_button = tk.Button(root, text="Calculate", command=calculate_tip)
calculate_button.grid(row=2, column=0, columnspan=2, pady=10)

# Labels to display the results
tip_label = tk.Label(root, text="Tip Amount: $0.00")
tip_label.grid(row=3, column=0, columnspan=2, pady=5)

total_label = tk.Label(root, text="Total Amount: $0.00")
total_label.grid(row=4, column=0, columnspan=2, pady=5)

# Run the Tkinter event loop
root.mainloop()