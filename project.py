import tkinter as tk
import mariadb
import sys 
from PIL import ImageTk, Image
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

# # Function to add a user
def add_user(conn,user_id, contact_number, email_address, name, birthdate, age):
    try:
        cursor = conn.cursor()
        query = "INSERT INTO user VALUES (?, ?, ?, ?, ?, ?)"
        params = (user_id, contact_number, email_address, name, birthdate, age)

        cursor.execute(query,params)

        print("Successfully added user!")
  
    except mariadb.Error as e:
        print(f"Error adding user: {e}")
        sys.exit(1)

def add_friend_group(conn,group_id,group_name,num_of_mem,date_created):
    try:
        cursor = conn.cursor()

        query = "INSERT INTO friend_group VALUES (?,?,?,?)"
        params = (group_id,group_name,num_of_mem,date_created)

        cursor.execute(query, params)

        conn.commit()

        print("Group added successfully!")

    except mariadb.Error as e:
        print(f"Error adding friend group: {e}")
        sys.exit(1)

def add_belongs_to(conn,user_id,group_id):
    try:
        cursor = conn.cursor()
        
        query = "INSERT INTO belongs_to VALUES (?,?)"
        params = (user_id,group_id)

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
        params = (user_id)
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


def update_friend_group_num_of_mem(conn, group_id, num_of_mem):
    try:
        cursor = conn.cursor()

        query = "UPDATE friend_group SET num_of_mem = ? WHERE group_id = ?"
        params = (num_of_mem, group_id)

        cursor.execute(query, params)
        conn.commit()

        print("Number of members updated successfully!")

    except mariadb.Error as e:
        print(f"Error updating number of members: {e}")
        sys.exit(1)




# # Here you can create the necessary Tkinter GUI elements and link them to the functions above

# root = tk.Tk()
# root.geometry('800x600') #set window size
# # myLabel1 = tk.Label(text='Hello World!')
# # myLabel2 = tk.Label(text='My name is Patricia.')

# # myLabel1.grid(row=0,column=0)
# # myLabel2.grid(row=1,column=1)

# image = Image.open("images/bgimg.jpg")
# image = image.resize((800, 600))

# bg_image = ImageTk.PhotoImage(image)
# background_label = tk.Label(image=bg_image)
# background_label.place(x=0, y=0, relwidth=1, relheight=1)

# # entry = tk.Entry()
# # entry.pack()

# # def submit():
# #     name = entry.get()  # Get the text entered in the entry widget
# #     getname = tk.Label(text=('Hello',name), fg='white', bg='black')
# #     getname.pack()

# # button = tk.Button(text="Submit", command=submit)
# # button.pack()

# # def myClick():
# #     myLabel = tk.Label(text='Look! I clicked a button.', fg='white', bg='black')
# #     myLabel.pack()

# # myButton = tk.Button(text='click me!', width=25, height=5, fg='blue', bg='red',command=myClick)
# # myButton.pack()

# # Example usage:
# # Initialize tables
# initialize_tables()

# #Add user
# add_user('00001', '09123456789', 'pivargas2@up.edu.ph', 'Patricia Vargas', '2001-12-04', 21)
# add_user('00002', '09123456789', 'sample@up.edu.ph', 'Pamela Margaret', '2005-12-06', 17)

# def showshow():
#     erm = show_user()
#     for i in erm:
#         showall = tk.Label(text=('hi',i))
#         showall.pack()

# showshow()

# userid = tk.Entry()
# userid.pack()

# def deluser():
#     user = userid.get()  # Get the text entered in the entry widget
#     delete_user(user)
#     showshow()

# delbutton = tk.Button(text='Delete a user', width=25, height=5, command=deluser)
# delbutton.pack()

# root.mainloop()

