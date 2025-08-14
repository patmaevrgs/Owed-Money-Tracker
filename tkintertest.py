import tkinter
from tkinter import ttk
from tkinter import messagebox

# def enter_data():
#     accepted = accept_var.get()
    
#     if accepted == "Accepted":
#         # User info
#         firstname = first_name_entry.get()
#         lastname = last_name_entry.get()
        
#         if firstname and lastname:
#             title = title_combobox.get()
#             age = age_spinbox.get()
#             nationality = nationality_combobox.get()
            
#             # Course info
#             registration_status = reg_status_var.get()
#             numcourses = numcourses_spinbox.get()
#             numsemesters = numsemesters_spinbox.get()
            
#             print("First name: ", firstname, "Last name: ", lastname)
#             print("Title: ", title, "Age: ", age, "Nationality: ", nationality)
#             print("# Courses: ", numcourses, "# Semesters: ", numsemesters)
#             print("Registration status", registration_status)
#             print("------------------------------------------")
#         else:
#             tkinter.messagebox.showwarning(title="Error", message="First name and last name are required.")
#     else:
#         tkinter.messagebox.showwarning(title="Error", message="You have not accepted the terms")

def view_expenses():
    # Replace this with your code to view expenses
    print("Viewing expenses")

def view_expenses_with_friend():
    # Replace this with your code to view expenses with a friend
    print("Viewing expenses with a friend")

def view_expenses_with_group():
    # Replace this with your code to view expenses with a group
    print("Viewing expenses with a group")

def view_balance():
    # Replace this with your code to view current balance
    print("Viewing current balance")

def view_friends_with_balance():
    # Replace this with your code to view friends with outstanding balance
    print("Viewing friends with outstanding balance")

def view_groups():
    # Replace this with your code to view all groups
    print("Viewing all groups")

def view_groups_with_balance():
    # Replace this with your code to view groups with outstanding balance
    print("Viewing groups with outstanding balance")

def add_expense():
    def save_expense_data():
        expense_id = expense_id_entry.get()
        balance = balance_entry.get()
        date_made = date_made_entry.get()
        user_id = user_id_entry.get()
        group_id = group_id_entry.get()
        
        # Save the expense data or perform any desired operations
        
        # Close the expense window
        expense_window.destroy()
        
        # Show a success message
        tkinter.messagebox.showinfo(title="Expense Added", message="Expense data saved successfully!")
    
    # Create a new window for adding an expense
    expense_window = tkinter.Toplevel(window)
    expense_window.title("Add Expense")
    
    expense_id_label = tkinter.Label(expense_window, text="Expense ID")
    expense_id_entry = tkinter.Entry(expense_window)
    expense_id_label.grid(row=0, column=0, padx=10, pady=5)
    expense_id_entry.grid(row=0, column=1, padx=10, pady=5)
    
    balance_label = tkinter.Label(expense_window, text="Balance")
    balance_entry = tkinter.Entry(expense_window)
    balance_label.grid(row=1, column=0, padx=10, pady=5)
    balance_entry.grid(row=1, column=1, padx=10, pady=5)
    
    date_made_label = tkinter.Label(expense_window, text="Date Made")
    date_made_entry = tkinter.Entry(expense_window)
    date_made_label.grid(row=2, column=0, padx=10, pady=5)
    date_made_entry.grid(row=2, column=1, padx=10, pady=5)
    
    user_id_label = tkinter.Label(expense_window, text="User ID")
    user_id_entry = tkinter.Entry(expense_window)
    user_id_label.grid(row=5, column=0, padx=10, pady=5)
    user_id_entry.grid(row=5, column=1, padx=10, pady=5)
    
    group_id_label = tkinter.Label(expense_window, text="Group ID")
    group_id_entry = tkinter.Entry(expense_window)
    group_id_label.grid(row=6, column=0, padx=10, pady=5)
    group_id_entry.grid(row=6, column=1, padx=10, pady=5)
    
    save_button = tkinter.Button(expense_window, text="Save", command=save_expense_data)
    save_button.grid(row=7, column=0, columnspan=2, padx=10, pady=10)

def add_user():
    def save_user_data():
        user_id = user_id_entry.get()
        contact_number = contact_number_entry.get()
        email_address = email_address_entry.get()
        name = name_entry.get()
        birthdate = birthdate_entry.get()
        age = age_entry.get()
        
        # Save the user data or perform any desired operations
        
        # Close the user window
        user_window.destroy()
        
        # Show a success message
        tkinter.messagebox.showinfo(title="User Added", message="User data saved successfully!")
    
    # Create a new window for adding user
    user_window = tkinter.Toplevel(window)
    user_window.title("Add User")
    
    user_id_label = tkinter.Label(user_window, text="User ID")
    user_id_entry = tkinter.Entry(user_window)
    user_id_label.grid(row=0, column=0, padx=10, pady=5)
    user_id_entry.grid(row=0, column=1, padx=10, pady=5)
    
    contact_number_label = tkinter.Label(user_window, text="Contact Number")
    contact_number_entry = tkinter.Entry(user_window)
    contact_number_label.grid(row=1, column=0, padx=10, pady=5)
    contact_number_entry.grid(row=1, column=1, padx=10, pady=5)
    
    email_address_label = tkinter.Label(user_window, text="Email Address")
    email_address_entry = tkinter.Entry(user_window)
    email_address_label.grid(row=2, column=0, padx=10, pady=5)
    email_address_entry.grid(row=2, column=1, padx=10, pady=5)
    
    name_label = tkinter.Label(user_window, text="Name")
    name_entry = tkinter.Entry(user_window)
    name_label.grid(row=3, column=0, padx=10, pady=5)
    name_entry.grid(row=3, column=1, padx=10, pady=5)
    
    birthdate_label = tkinter.Label(user_window, text="Birthdate")
    birthdate_entry = tkinter.Entry(user_window)
    birthdate_label.grid(row=4, column=0, padx=10, pady=5)
    birthdate_entry.grid(row=4, column=1, padx=10, pady=5)
    
    age_label = tkinter.Label(user_window, text="Age")
    age_entry = tkinter.Entry(user_window)
    age_label.grid(row=5, column=0, padx=10, pady=5)
    age_entry.grid(row=5, column=1, padx=10, pady=5)
    
    save_button = tkinter.Button(user_window, text="Save", command=save_user_data)
    save_button.grid(row=6, column=0, columnspan=2, padx=10, pady=10)
    

def delete_expense():
    def confirm_delete_expense():
        expense_id = expense_id_entry.get()
        
        # Perform the deletion of the expense based on the expense ID
        
        # Show a success message
        tkinter.messagebox.showinfo(title="Expense Deleted", message=f"Expense with ID {expense_id} has been deleted successfully!")
        
        # Close the delete expense window
        delete_window.destroy()
    
    # Create a new window for deleting an expense
    delete_window = tkinter.Toplevel(window)
    delete_window.title("Delete Expense")
    
    expense_id_label = tkinter.Label(delete_window, text="Expense ID")
    expense_id_entry = tkinter.Entry(delete_window)
    expense_id_label.grid(row=0, column=0, padx=10, pady=5)
    expense_id_entry.grid(row=0, column=1, padx=10, pady=5)
    
    delete_button = tkinter.Button(delete_window, text="Delete", command=confirm_delete_expense)
    delete_button.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

window = tkinter.Tk()
window.title("Expense Tracker")

frame = tkinter.Frame(window)
frame.pack()

# Buttons for each feature

add_user_button = tkinter.Button(frame, text="Add User", command=add_user)
add_user_button.grid(row=0, column=0, padx=10, pady=5)

add_user_button = tkinter.Button(frame, text="Add Expense", command=add_expense)
add_user_button.grid(row=0, column=1, padx=10, pady=5)

expenses_button = tkinter.Button(frame, text="View Expenses", command=view_expenses)
expenses_button.grid(row=1, column=1, padx=10, pady=5)

friend_expenses_button = tkinter.Button(frame, text="View Expenses with a Friend", command=view_expenses_with_friend)
friend_expenses_button.grid(row=1, column=0, padx=10, pady=5)

group_expenses_button = tkinter.Button(frame, text="View Expenses with a Group", command=view_expenses_with_group)
group_expenses_button.grid(row=2, column=0, padx=10, pady=5)

delete_expense_button = tkinter.Button(frame, text="Delete Expense", command=delete_expense)
delete_expense_button.grid(row=2, column=1, padx=10, pady=5)

balance_button = tkinter.Button(frame, text="View Current Balance", command=view_balance)
balance_button.grid(row=3, column=0, padx=10, pady=5)

friends_balance_button = tkinter.Button(frame, text="View Friends with Outstanding Balance", command=view_friends_with_balance)
friends_balance_button.grid(row=4, column=0, padx=10, pady=5)

groups_button = tkinter.Button(frame, text="View All Groups", command=view_groups)
groups_button.grid(row=5, column=0, padx=10, pady=5)

groups_balance_button = tkinter.Button(frame, text="View Groups with Outstanding Balance", command=view_groups_with_balance)
groups_balance_button.grid(row=6, column=0, padx=10, pady=5)

window.mainloop()
