 # Tip Calculator Project

def tip_calculator(bill, tip_percent, people):
    tip_amount = (bill * tip_percent) / 100
    total_bill = bill + tip_amount
    share_per_person = total_bill / people
    
    print(f"Bill amount: ₹{bill:.2f}")
    print(f"Tip ({tip_percent}%): ₹{tip_amount:.2f}")
    print(f"Total bill with tip: ₹{total_bill:.2f}")
    print(f"Each person pays: ₹{share_per_person:.2f}")

# Example usage:
bill_amount = float(input("Enter total bill amount (₹): "))
tip_percent = float(input("Enter tip percentage: "))
people_count = int(input("Enter number of people: "))

tip_calculator(bill_amount, tip_percent, people_count)
How it works
The user inputs the bill amount, tip percentage, and number of people.

The program calculates the total tip amount.

It adds the tip to the bill to get the total.

Finally, it divides the total by the number of people to find how much each should pay.

Would you like me to make a GUI (Graphical User Interface) version of this tip calculator using Tkinter?