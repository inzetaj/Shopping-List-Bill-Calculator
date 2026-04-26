"""
Name: Andre Stokes
Date: 4/25/2026
Purpose: to calculate shopping bill
"""

#imports
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

#Create Window
window = tk.Tk()
window.title("Shopping List Calculator")
window.geometry ("750x800")
window.configure(bg="black")

#Title
title = tk.Label(
    window,
    text="Shopping List Calculator",
    fg="lime",
    bg="black",
    font=("Courier", 18, "bold"))
title.pack(pady=10)

#Global
subtotal = 0
item_number = 1
item_amount = 0
item_name =" "

#Receipt Box/add item function (need to include item_amount and item_name)
def add_item():
    global subtotal, item_number, item_amount, item_name

    try:

        #Get item amount
        item_amount = float(item_amount_entry.get())
        
        # Get price from entry
        price = float(price_entry.get())*item_amount

        # Add to subtotal
        subtotal += price

        # get item_name from entry
        item_name = item_entry_name.get()

        # Display item and name in receipt

        receipt_box.insert (tk.END, f"(")
        receipt_box.insert (tk.END, f"{item_name}")
        receipt_box.insert (tk.END, f") ")
        receipt_box.insert (tk.END, f"Item {item_number}: ${price:.2f}\n")
        
        #Increase item number
        item_number += 1

        # Clear entry box
        price_entry.delete(0, tk.END)
        item_entry_name.delete(0, tk.END)
        item_amount_entry.delete(0, tk.END)


    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

#Clear Receipt (keep the same)
def clear_receipt():
    receipt_box.delete("1.0", tk.END)

#Calculate Total Function (
def calculate_total():

    #try is to calculate tax rate
    try:
        #Add tax rate
        tax_rate = float(tax_rate_entry.get())
        
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid tax number.")
        
    tax = subtotal * tax_rate
    total = subtotal + tax

    receipt_box.insert(tk.END, "----------------------\n")
    
    time = datetime.now().strftime("%m/%d/%Y %H:%M:%S")
    receipt_box.insert(tk.END, f"{time}\n")
        
    receipt_box.insert(tk.END, f"Subtotal: ${subtotal:.2f}\n")
    receipt_box.insert(tk.END, f"Tax: ${tax:.2f}\n") 
    receipt_box.insert(tk.END, f"Final Total: ${total:.2f}\n")
    receipt_box.insert(tk.END, "----------------------\n")


    
#GUI LAYOUT

#item price and ammount frame
prince_and_ammount_frame = tk.Frame(window, bg="black")
prince_and_ammount_frame.pack(pady=10)

#Item Price label and Entry Box
price_label = tk.Label(prince_and_ammount_frame, text="Enter Item Price")
price_label.grid(row=0, column=0, padx=10, pady=5)

price_entry = tk.Entry(prince_and_ammount_frame)
price_entry.grid(row=1, column=0, padx=5)

#Item ammount Label and Entry Box
tk.Label(prince_and_ammount_frame, text="Enter Item Amount").grid(row=0, column=1, padx=10, pady=5)

item_amount_entry = tk.Entry(prince_and_ammount_frame)
item_amount_entry.grid(row=1, column=1, padx=5)


#Item name label and Entry Box
tk.Label(window, text="Enter Item Name").pack(pady=5)

item_entry_name = tk.Entry(window)
item_entry_name.pack(pady=5)

#Add item buttons
add_button = tk.Button(window, text="Add Item")
add_button.pack(pady=15)

#divider
divider = tk.Frame(window, height=2, bg="white", bd=0)
divider.pack(fill="x", padx=10, pady=10)

#Tax rate label and entry and button
tk.Label(window, text="Enter Tax Rate (Numbers Only: 100-0.0000001)").pack(pady=5)

tax_rate_entry = tk.Entry(window)
tax_rate_entry.pack(pady=5)

tax_rate_button = tk.Button(window, text="Add Tax Rate, Click Only Once")
tax_rate_button.pack(pady=5)
#Calculate total Button
calc_button = tk.Button(window, text="Calculate Total")
calc_button.pack(pady=10)

#receipt display
receipt_box = tk.Text(window, width=40, height=20)
receipt_box.pack(pady=10)

#clear receipt
clear_receipt_button = tk.Button(window, text="Clear Receipt")
clear_receipt_button.pack(pady=15)

#part 6 connect buttons
add_button.config(command=add_item)
calc_button.config(command=calculate_total)
clear_receipt_button.config(command=clear_receipt)
    
#Run window
window.mainloop()
