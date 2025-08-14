import tkinter as tk
import mariadb
import sys 
from PIL import ImageTk, Image
from datetime import date
# Function to execute SQL queries
try:
    conn = mariadb.connect(
        user="root",
        password="useruser",
        host="localhost",
        port=3306,
        database="cashapp"

    )

except mariadb.Error as e:
    print(f"Error connecting to MariaDB Platform: {e}")
    sys.exit(1)

def view_all_expenses(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expense")
    expenses = cursor.fetchall()
    cursor.close()

    print("\n=== All Expenses ===")
    if expenses:
        for expense in expenses:
            print(f"Expense ID: {expense[0]}")
            print(f"Balance: {expense[1]}")
            print(f"Date Made: {expense[2]}")
            print(f"Date Paid: {expense[3]}")
            print(f"Paid By: {expense[4]}")
            print(f"User ID: {expense[5]}")
            print(f"Group ID: {expense[6]}")
            print("--------------")
    else:
        print("No expenses found.")

# # Function to add an expense
def add_expense(conn,expense_id, balance, date_made, date_paid, is_paid_by, user_id, group_id):
    try:
        cursor = conn.cursor()

        query = "INSERT INTO expense (expense_id, balance, date_made, date_paid, is_paid_by, user_id, group_id) VALUES (?, ?, ?, ?, ?, ?, ?)"
        params = (expense_id, balance, date_made, date_paid, is_paid_by, user_id, group_id)

        cursor.execute(query, params)

        conn.commit()

        print("Expense added successfully!")

    except mariadb.Error as e:
        print(f"Error adding expense: {e}")
        sys.exit(1)

def view_all_users(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()
    cursor.close()

    print("\n=== All Users ===")
    if users:
        for user in users:
            print(f"User ID: {user[0]}")
            print(f"Phone: {user[1]}")
            print(f"Email: {user[2]}")
            print(f"Name: {user[3]}")
            print(f"Birthdate: {user[4]}")
            print(f"Age: {user[5]}")
            print("--------------")
    else:
        print("No users found.")

# # Function to add a user
def add_user(conn,user_id, contact_number, email_address, name, birthdate, age):
    try:
        cursor = conn.cursor()

        cursor.execute("SELECT user_id FROM user ORDER BY user_id DESC LIMIT 1")
        last_user_id = cursor.fetchone()

        if last_user_id:
            # Increment the last user_id
            user_id = str(int(last_user_id[0]) + 1).zfill(5)
        else:
            # Set user_id to 00001 if there are no users yet
            user_id = "00001"
        
        query = "INSERT INTO user VALUES (?, ?, ?, ?, ?, ?)"
        params = (user_id, contact_number, email_address, name, birthdate, age)
        print(user_id)
        cursor.execute(query,params)

        conn.commit()

        print("Successfully added user!")
  
    except mariadb.Error as e:
        print(f"Error adding user: {e}")
        sys.exit(1)

def add_friend_group(conn,group_id,group_name,num_of_mem,date_created):
    try:
        cursor = conn.cursor()

        # Get the last inserted group_id from the friend_group table
        cursor.execute("SELECT MAX(group_id) FROM friend_group")
        result = cursor.fetchone()
        last_group_id = result[0] if result[0] else 0

        # Increment the last group_id by 1
        group_id = str(int(last_group_id) + 1).zfill(5)

        query = "INSERT INTO friend_group VALUES (?, ?, ?, ?)"
        params = (group_id, group_name, num_of_mem, date_created)

        cursor.execute(query, params)
        conn.commit()

        print("Group added successfully!")

    except mariadb.Error as e:
        print(f"Error adding friend group: {e}")
        sys.exit(1)


def update_friend_group_num_of_mem(conn, group_id):
    try:
        cursor = conn.cursor()

        # Get the current number of members for the friend group
        query_select = "SELECT num_of_mem FROM friend_group WHERE group_id = ?"
        cursor.execute(query_select, (group_id,))
        current_num_of_mem = cursor.fetchone()[0]

        # Increment the number of members by 1
        new_num_of_mem = current_num_of_mem + 1

        # Update the number of members in the friend group
        query_update = "UPDATE friend_group SET num_of_mem = ? WHERE group_id = ?"
        cursor.execute(query_update, (new_num_of_mem, group_id))
        conn.commit()

        print("Number of members updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating number of members: {e}")
        sys.exit(1)

def add_belongs_to(conn,user_id,group_id):
    try:
        cursor = conn.cursor()
        
        query = "INSERT INTO belongs_to VALUES (?,?)"
        params = (user_id,group_id)
        update_friend_group_num_of_mem(conn,group_id)
        print("Belongs_to added successfully!")

    except mariadb.Error as e:
        print(f"Error adding belongs_to: {e}")
        sys.exit(1)

# # Function to delete an expense
def delete_expense(conn, expense_id):
    try:

        cursor = conn.cursor()

        query = "DELETE FROM expense WHERE expense_id = ?"
        params = (expense_id,)
        cursor.execute(query, params)
        
        conn.commit()

        print("Expense deleted successfully!")

    except mariadb.Error as e:
        print(f"Error deleting expense: {e}")
        sys.exit(1)

# # Function to delete a user
def delete_user(conn,user_id):
    try:
        cursor = conn.cursor()
        queries = [
            "DELETE FROM expense WHERE user_id = ?",
            "DELETE FROM belongs_to WHERE user_id= ?",
            "DELETE FROM user WHERE user_id = ?"
            ]
        params = (user_id,)
        for query in queries:
            cursor.execute(query, params)
        conn.commit()
        print("Succesfully deleted user!")
    except mariadb.Error as e:
        print(f"Error deleting user: {e}")
        sys.exit(1)

# # Function to delete a friend group
def delete_friend_group(conn,group_id,):
    try:
        cursor = conn.cursor()
        queries = [
            "DELETE FROM expense WHERE group_id = ?",
            "DELETE FROM belongs_to WHERE group_id= ?",
            "DELETE FROM user WHERE group_id = ?"
            ]
        params = (group_id)
        for query in queries:
            cursor.execute(query, params)
        conn.commit()
        print("Succesfully deleted friend_group!")
    except mariadb.Error as e:
        print(f"Error deleting friend_group: {e}")
        sys.exit(1)

def delete_belongs_to(conn,user_id,group_id):
    try:

        cursor = conn.cursor()

        query = "DELETE FROM belongs_to WHERE user_id = ? AND group_id = ?"
        params = (user_id,group_id)
        cursor.execute(query, params)
        
        conn.commit()

        print("belongs_to deleted successfully!")

    except mariadb.Error as e:
        print(f"Error deleting belongs_to: {e}")
        sys.exit(1)

# Function to search for an expense
def search_expense(conn, expense_id):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM expense WHERE expense_id = ?"
        params = (expense_id,)

        cursor.execute(query, params)
        result = cursor.fetchall()

        if len(result) > 0:
            for row in result:
                print("Expense ID:", row[0])
                print("Balance:", row[1])
                print("Date Made:", row[2])
                print("Date Paid:", row[3])
                print("Is Paid By:", row[4])
                print("User ID:", row[5])
                print("Group ID:", row[6])
                print("--------------------------")
        else:
            print("No expense found with the provided expense ID.")

    except mariadb.Error as e:
        print(f"Error searching expense: {e}")
        sys.exit(1)

# Function to search for a user
def search_user(conn, user_id):
    try:
        cursor = conn.cursor()
        query = "SELECT * FROM user WHERE user_id = ?"
        params = (user_id,)
        cursor.execute(query, params)
        result = cursor.fetchall()
        
        if result:
            print("User found:")
            for row in result:
                print("User ID:", row[0])
                print("Contact Number:", row[1])
                print("Email Address:", row[2])
                print("Name:", row[3])
                print("Birthdate:", row[4])
                print("Age:", row[5])
                print("------------------")
        else:
            print("User not found.")

    except mariadb.Error as e:
        print(f"Error searching user: {e}")
        sys.exit(1)

def search_friend_group(conn, group_id):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM friend_group WHERE group_id = ?"
        params = (group_id,)

        cursor.execute(query, params)

        result = cursor.fetchall()

        if result:
            for row in result:
                print("Group ID:", row[0])
                print("Group Name:", row[1])
                print("Number of Members:", row[2])
                print("Date Created:", row[3])
                print("------------------")
        else:
            print("No friend group found with the specified ID.")

    except mariadb.Error as e:
        print(f"Error searching for friend group: {e}")
        sys.exit(1)


def search_belongsto(conn, user_id):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM belongs_to WHERE user_id = ?"
        params = (user_id,)

        cursor.execute(query, params)

        result = cursor.fetchall()

        if result:
            for row in result:
                print("User ID:", row[0])
                print("Group ID:", row[1])
                print("------------------")
        else:
            print("No relationship found for the specified user.")

    except mariadb.Error as e:
        print(f"Error searching for relationship: {e}")
        sys.exit(1)

def update_expense(conn, expense_id, is_paid_by):
    try:
        cursor = conn.cursor()

        query = "UPDATE expense SET date_paid = CURDATE(), is_paid_by = ? WHERE expense_id = ?"
        params = (is_paid_by, expense_id)

        cursor.execute(query, params)
        conn.commit()

        print("User updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating expense: {e}")
        sys.exit(1)

def update_user_contact_number(conn, user_id, contact_number):
    try:
        cursor = conn.cursor()

        query = "UPDATE user SET contact_number = ? WHERE user_id = ?"
        params = (contact_number, user_id)

        cursor.execute(query, params)
        conn.commit()

        print("Contact number updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating contact number: {e}")
        sys.exit(1)


def update_user_email_address(conn, user_id, email_address):
    try:
        cursor = conn.cursor()

        query = "UPDATE user SET email_address = ? WHERE user_id = ?"
        params = (email_address, user_id)

        cursor.execute(query, params)
        conn.commit()

        print("Email address updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating email address: {e}")
        sys.exit(1)


def update_user_name(conn, user_id, name):
    try:
        cursor = conn.cursor()

        query = "UPDATE user SET name = ? WHERE user_id = ?"
        params = (name, user_id)

        cursor.execute(query, params)
        conn.commit()

        print("Name updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating name: {e}")
        sys.exit(1)

def update_friend_group_name(conn, group_id, group_name):
    try:
        cursor = conn.cursor()

        query = "UPDATE friend_group SET group_name = ? WHERE group_id = ?"
        params = (group_name, group_id)

        cursor.execute(query, params)
        conn.commit()

        print("Group name updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating group name: {e}")
        sys.exit(1)




# view_expenses_by_month(conn, "05", "2023")
# Function to view all expenses made within a month
def view_expenses_by_month(conn, month, year):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM expense WHERE MONTH(date_made) = ? AND YEAR(date_made) = ?"
        params = (month, year)

        cursor.execute(query, params)
        result = cursor.fetchall()

        if result:
            for row in result:
                print("Expense ID:", row[0])
                print("Balance:", row[1])
                print("Date Made:", row[2])
                print("Date Paid:", row[3])
                print("Is Paid By:", row[4])
                print("User ID:", row[5])
                print("Group ID:", row[6])
                print("--------------------------")
        else:
            print("No expenses found within the specified month.")

    except mariadb.Error as e:
        print(f"Error viewing expenses: {e}")
        sys.exit(1)

# view_expenses_with_friend(conn, "00007")
# Function to view all expenses made with a friend
def view_expenses_with_friend(conn, friend_id):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM expense WHERE user_id = ?"
        params = (friend_id,)

        cursor.execute(query, params)
        result = cursor.fetchall()

        if result:
            for row in result:
                print("Expense ID:", row[0])
                print("Balance:", row[1])
                print("Date Made:", row[2])
                print("Date Paid:", row[3])
                print("Is Paid By:", row[4])
                print("User ID:", row[5])
                print("Group ID:", row[6])
                print("--------------------------")
        else:
            print("No expenses found with the specified friend.")

    except mariadb.Error as e:
        print(f"Error viewing expenses: {e}")
        sys.exit(1)

# view_expenses_with_group(conn, "group_id")
# Function to view all expenses made with a group
def view_expenses_with_group(conn, group_id):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM expense WHERE group_id = ?"
        params = (group_id,)

        cursor.execute(query, params)
        result = cursor.fetchall()

        if result:
            for row in result:
                print("Expense ID:", row[0])
                print("Balance:", row[1])
                print("Date Made:", row[2])
                print("Date Paid:", row[3])
                print("Is Paid By:", row[4])
                print("User ID:", row[5])
                print("Group ID:", row[6])
                print("--------------------------")
        else:
            print("No expenses found with the specified group.")

    except mariadb.Error as e:
        print(f"Error viewing expenses: {e}")
        sys.exit(1)

# view_current_balance(conn, "user_id")
# Function to view the current balance from all expenses for a user
def view_current_balance(conn, user_id):
    try:
        cursor = conn.cursor()

        query = "SELECT SUM(balance) FROM expense WHERE user_id = ? AND is_paid_by IS NULL"
        params = (user_id,)

        cursor.execute(query, params)
        result = cursor.fetchone()

        balance = result[0] if result[0] else 0
        print("Current balance:", balance)

    except mariadb.Error as e:
        print(f"Error viewing current balance: {e}")
        sys.exit(1)

# view_friends_with_balance(conn)
# Function to view all friends with outstanding balance
def view_friends_with_balance(conn):
    try:
        cursor = conn.cursor()

        query = "SELECT u.name, SUM(e.balance) FROM user u JOIN expense e ON u.user_id = e.user_id WHERE e.is_paid_by IS NULL GROUP BY u.user_id HAVING SUM(e.balance) > 0"

        cursor.execute(query)
        results = cursor.fetchall()

        if len(results) > 0:
            for row in results:
                friend_name = row[0]
                balance = row[1]
                print(f"Friend: {friend_name}\nBalance: {balance}\n")
        else:
            print("No friends with outstanding balances.")

    except mariadb.Error as e:
        print(f"Error viewing friends with balance: {e}")
        sys.exit(1)

# view_all_friend_groups(conn)
# Function to view all friend groups
def view_all_friend_groups(conn):
    try:
        cursor = conn.cursor()

        query = "SELECT * FROM friend_group"

        cursor.execute(query)
        results = cursor.fetchall()

        if len(results) > 0:
            for row in results:
                group_id = row[0]
                group_name = row[1]
                num_of_mem = row[2]
                date_created = row[3]
                print(f"Group ID: {group_id}")
                print(f"Group Name: {group_name}")
                print(f"Number of Members: {num_of_mem}")
                print(f"Date Created: {date_created}")
                print("------------------")
        else:
            print("No friend groups found.")

    except mariadb.Error as e:
        print(f"Error viewing friend groups: {e}")
        sys.exit(1)

# view_friend_groups_with_balance(conn)
# Function to view all friend groups with outstanding balance
def view_friend_groups_with_balance(conn):
    try:
        cursor = conn.cursor()

        query = "SELECT fg.group_id, fg.group_name, SUM(e.balance) FROM friend_group fg JOIN expense e ON fg.group_id = e.group_id WHERE e.is_paid_by IS NULL GROUP BY fg.group_id HAVING SUM(e.balance) > 0"

        cursor.execute(query)
        results = cursor.fetchall()

        if len(results) > 0:
            for row in results:
                group_id = row[0]
                group_name = row[1]
                balance = row[2]
                print(f"Group ID: {group_id}")
                print(f"Group Name: {group_name}")
                print(f"Outstanding Balance: {balance}")
                print("------------------")
        else:
            print("No friend groups with an outstanding balance found.")

    except mariadb.Error as e:
        print(f"Error viewing friend groups with balance: {e}")
        sys.exit(1)


def display_main_menu():
    print("----- CashApp Menu -----")
    print("1. Expenses")
    print("2. Users")
    print("3. Friend Groups")
    print("0. Exit")

    choice = input("Enter your choice: ")
    return choice

def display_expenses_menu():
    print("----- Expenses Menu -----")
    print("1. Add Expense")
    print("2. Delete Expense")
    print("3. Search Expense")
    print("4. Update Expense To Be Paid")
    print("5. View Expenses by Month")
    print("6. View Expenses with a Friend")
    print("7. View Expenses with a Group")
    print("8. View All Expenses")
    print("0. Back")

    choice = input("Enter your choice: ")
    return choice

def display_users_menu():
    print("----- Users Menu -----")
    print("1. Add User")
    print("2. Delete User")
    print("3. Search User")
    print("4. Update User Contact Number")
    print("5. Update User Email Address")
    print("6. Update User Name")
    print("7. View All Users")
    print("0. Back")

    choice = input("Enter your choice: ")
    return choice

def display_friend_groups_menu():
    print("----- Friend Groups Menu -----")
    print("1. Add Friend Group")
    print("2. Delete Friend Group")
    print("3. Search Friend Group")
    print("4. Update Friend Group Name")
    print("5. Add User to Group")
    print("0. Back")

    choice = input("Enter your choice: ")
    return choice

# Function to get the last known expense ID from the database
def get_last_expense_id(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT MAX(CAST(expense_id AS UNSIGNED)) FROM expense")
    result = cursor.fetchone()[0]
    cursor.close()
    return result if result is not None else 0

# Function to format the expense ID as a string of length 5
def format_expense_id(expense_id):
    return str(expense_id).zfill(5)



while True:
    main_choice = display_main_menu()

    if main_choice == "1":
        # Expenses menu
        while True:
            expenses_choice = display_expenses_menu()

            if expenses_choice == "1":
                last_expense_id = get_last_expense_id(conn)
                next_expense_id = last_expense_id + 1
                expense_id = format_expense_id(next_expense_id)
                
                balance = input("Enter the balance: ")
                date_made = str(date.today())
                user_id = input("Enter the user ID: ")
                group_id = input("Enter the group ID (leave empty if none): ")
                
                if group_id == "":
                    group_id = None
                add_expense(conn, expense_id, balance, date_made,None, None, user_id, group_id)
                # Add Expense

            elif expenses_choice == "2":
                expense_id = input("Enter the expense ID: ")
                delete_expense(conn, expense_id)
                # Delete Expense

            elif expenses_choice == "3":
                expense_id = input("Enter the expense ID: ")
                search_expense(conn, expense_id)
                # Search Expense

            elif expenses_choice == "4":
                expense_id = input("Enter the expense ID: ")
                is_paid_by = input("Enter the user ID of the person who paid: ")
                update_expense(conn, expense_id, is_paid_by)
                # Update Expense

            elif expenses_choice == "5":
                month = input("Enter the month (01,02,03,...,12): ")
                year = input("Enter the year (YYYY): ")
                view_expenses_by_month(conn, month, year)
                # View Expenses by Month

            elif expenses_choice == "6":
                friend_id = input("Enter the friend ID: ")
                view_expenses_with_friend(conn, friend_id)
                # View Expenses with a Friend

            elif expenses_choice == "7":
                group_id = input("Enter the group ID: ")
                view_expenses_with_group(conn, group_id)
                # View Expenses with a Group
            elif expenses_choice == "8":
                view_all_expenses(conn)
            elif expenses_choice == "0":
                print()
                # Go back to the main menu
                break

            else:
                print("Invalid choice. Please try again.")

    elif main_choice == "2":
        # Users menu
        while True:
            users_choice = display_users_menu()

            if users_choice == "1":
                contact_number = input("Enter contact number: ")
                email_address = input("Enter email address: ")
                name = input("Enter name: ")
                birthdate = input("Enter birthdate (YYYY-MM-DD): ")
                age = input("Enter age: ")

                add_user(conn,"", contact_number, email_address, name, birthdate, age)
                # Add User

            elif users_choice == "2":
                user_id = input("Enter the user ID: ")
                delete_user(conn, user_id)
                # Delete User

            elif users_choice == "3":
                user_id = input("Enter the user ID: ")
                search_user(conn, user_id)
                # Search User

            elif users_choice == "4":
                user_id = input("Enter the user ID: ")
                contact_number = input("Enter contact number: ")
                update_user_contact_number(conn, user_id, contact_number)
                # Update User Contact Number

            elif users_choice == "5":
                user_id = input("Enter the user ID: ")
                email_address = input("Enter email address: ")
                update_user_email_address(conn, user_id, email_address)
                # Update User Email Address

            elif users_choice == "6":
                user_id = input("Enter the user ID: ")
                name = input("Enter name: ")
                update_user_name(conn, user_id, name)
                # Update User Name

            elif users_choice == "7":
                view_all_users(conn)

            elif users_choice == "0":
                print()
                # Go back to the main menu
                break

            else:
                print("Invalid choice. Please try again.")

    elif main_choice == "3":
        # Friend Groups menu
        while True:
            friend_groups_choice = display_friend_groups_menu()

            if friend_groups_choice == "1":
                group_name = input("Enter group name: ")
                date_created = str(date.today())

                add_friend_group(conn,"", group_name, 0, date_created)
                # Add Friend Group

            elif friend_groups_choice == "2":
                group_id = input("Enter the group ID: ")
                delete_friend_group(conn, group_id)
                # Delete Friend Group

            elif friend_groups_choice == "3":
                group_id = input("Enter the group ID: ")
                search_friend_group(conn, group_id)
                # Search Friend Group

            elif friend_groups_choice == "4":
                group_id = input("Enter the group ID: ")
                name = input("Enter group name: ")
                update_friend_group_name(conn, group_id, name)
                # Update Friend Group Name

            elif friend_groups_choice == "5":
                user_id = input("Enter the user ID: ")
                group_id = input("Enter the group ID: ")
                add_belongs_to(conn, user_id, group_id)
                # Add User to Group

            elif friend_groups_choice == "0":
                print()
                # Go back to the main menu
                break

            else:
                print("Invalid choice. Please try again.")

    elif main_choice == "0":
        # Exit the program
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")