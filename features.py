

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
