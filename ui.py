import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk, Image

root =tk.Tk()
root.geometry('700x500')
root.title('CMSC 127')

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
        tk.messagebox.showinfo(title="User Added", message="User data saved successfully!")
    
    # Create a new window for adding user
    user_window = tk.Toplevel(root)
    user_window.title("Add User")
    
    user_id_label = tk.Label(user_window, text="User ID")
    user_id_entry = tk.Entry(user_window)
    user_id_label.grid(row=0, column=0, padx=10, pady=5)
    user_id_entry.grid(row=0, column=1, padx=10, pady=5)
    
    contact_number_label = tk.Label(user_window, text="Contact Number")
    contact_number_entry = tk.Entry(user_window)
    contact_number_label.grid(row=1, column=0, padx=10, pady=5)
    contact_number_entry.grid(row=1, column=1, padx=10, pady=5)
    
    email_address_label = tk.Label(user_window, text="Email Address")
    email_address_entry = tk.Entry(user_window)
    email_address_label.grid(row=2, column=0, padx=10, pady=5)
    email_address_entry.grid(row=2, column=1, padx=10, pady=5)
    
    name_label = tk.Label(user_window, text="Name")
    name_entry = tk.Entry(user_window)
    name_label.grid(row=3, column=0, padx=10, pady=5)
    name_entry.grid(row=3, column=1, padx=10, pady=5)
    
    birthdate_label = tk.Label(user_window, text="Birthdate")
    birthdate_entry = tk.Entry(user_window)
    birthdate_label.grid(row=4, column=0, padx=10, pady=5)
    birthdate_entry.grid(row=4, column=1, padx=10, pady=5)
    
    age_label = tk.Label(user_window, text="Age")
    age_entry = tk.Entry(user_window)
    age_label.grid(row=5, column=0, padx=10, pady=5)
    age_entry.grid(row=5, column=1, padx=10, pady=5)
    
    save_button = tk.Button(user_window, text="Save", command=save_user_data)
    save_button.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

def home_page():
    global img
    home_frame = tk.Frame(main_frame)
    # lb = tk.Label(home_frame, text='Home Page\n\nPage: 1', font=('Bold',30))
    # lb.pack()

    # panel = tk.Label(home_frame, image=img)
    # panel.pack(side='bottom', fill='both')

    # bgimg = tk.PhotoImage(file='images/bgreal.png')
    # img_lb = tk.Label(home_frame, image=bgimg, bd=2, relief=tk.SOLID)

    # img_lb.pack(side=tk.LEFT)
    # Label(home_frame,image=img).place(x=50,y=50)

    home_canvas = tk.Canvas(home_frame, width=550,height=500, highlightbackground='black', highlightthickness=2)
    home_canvas.pack(fill='both',expand=True)

    image = Image.open("images/homepage.png")
    image = image.resize((550, 500))

    img = ImageTk.PhotoImage(image)
    # img = tk.PhotoImage(file='images/bgreal.png')
    home_canvas.create_image(0,0, image=img, anchor='nw')

    # home_canvas.create_text(400,250, text='hi')

    # havebg = tk.Label(home_frame, image=bgg)
    # havebg.place(x=0,y=0, relwidth=1, relheight=1)

    home_frame.pack()

def mycommand():
    text.config(text='clicked')

def user_page():
    global userimg
    global addbtn
    global updatebtn
    global searchbtn
    global deletebtn
    global viewbtn

    user_frame = tk.Frame(main_frame)

    user_canvas = tk.Canvas(user_frame, width=550,height=500, highlightbackground='black', highlightthickness=2)
    user_canvas.pack(fill='both',expand=True)

    image = Image.open("images/userpage.jpg")
    image = image.resize((550, 500))

    userimg = ImageTk.PhotoImage(image)
    user_canvas.create_image(0,0, image=userimg, anchor='nw')

    addimg = Image.open("images/addbtn.jpg")
    addimg = addimg.resize((180, 90))
    addbtn = ImageTk.PhotoImage(addimg)
    
    addbutton = tk.Button(user_frame, image=addbtn, command=add_user, borderwidth=0)
    addbutton_window = user_canvas.create_window(80,150, anchor='nw', window=addbutton)
    
    updateimg = Image.open("images/userupdate.jpg")
    updateimg = updateimg.resize((200, 100))
    updatebtn = ImageTk.PhotoImage(updateimg)
    
    updatebutton = tk.Button(user_frame, image=updatebtn, command=mycommand, borderwidth=0)
    updatebutton_window = user_canvas.create_window(275,170, anchor='nw', window=updatebutton)

    searchimg = Image.open("images/usersearch.jpg")
    searchimg = searchimg.resize((200, 100))
    searchbtn = ImageTk.PhotoImage(searchimg)
    
    searchbutton = tk.Button(user_frame, image=searchbtn, command=mycommand, borderwidth=0)
    searchbutton_window = user_canvas.create_window(45,260, anchor='nw', window=searchbutton)

    deleteimg = Image.open("images/userdelete.jpg")
    deleteimg = deleteimg.resize((230, 120))
    deletebtn = ImageTk.PhotoImage(deleteimg)
    
    deletebutton = tk.Button(user_frame, image=deletebtn, command=mycommand, borderwidth=0)
    deletebutton_window = user_canvas.create_window(280,285, anchor='nw', window=deletebutton)

    viewimg = Image.open("images/userview.jpg")
    viewimg = viewimg.resize((170, 70))
    viewbtn = ImageTk.PhotoImage(viewimg)
    
    viewbutton = tk.Button(user_frame, image=viewbtn, command=mycommand, borderwidth=0)
    viewbutton_window = user_canvas.create_window(95,375, anchor='nw', window=viewbutton)

    # img_window = user_canvas.create_window(10,10,anchor='nw',window=img_label)
    # img_label.pack()

    # addbutton = tk.Button(user_frame, image=addbtn,command=mycommand, borderwidth=0)
    # addbutton_window = user_canvas.create_window(10,10,anchor='nw',window=addbutton)
    
    # text = tk.Label(user_frame, text='')
    # text.pack(pady=30)

    
    # lb = tk.Label(user_frame, text='User Page\n\nPage: 2', font=('Bold',30))
    # lb.pack()

    # button = tk.Button(user_frame, text='Click me!')
    # button.pack()

    user_frame.pack()

def expense_page():
    global expenseimg
    global addbtn
    global updatebtn
    global searchbtn
    global deletebtn
    global viewbtn

    expense_frame = tk.Frame(main_frame)
    
    expense_canvas = tk.Canvas(expense_frame, width=550,height=500, highlightbackground='black', highlightthickness=2)
    expense_canvas.pack(fill='both',expand=True)

    image = Image.open("images/expensepage.jpg")
    image = image.resize((550, 500))

    expenseimg = ImageTk.PhotoImage(image)
    expense_canvas.create_image(0,0, image=expenseimg, anchor='nw')

    addimg = Image.open("images/expenseadd.jpg")
    addimg = addimg.resize((180, 90))
    addbtn = ImageTk.PhotoImage(addimg)
    
    addbutton = tk.Button(expense_frame, image=addbtn, command=add_user, borderwidth=0)
    addbutton_window = expense_canvas.create_window(80,150, anchor='nw', window=addbutton)
    
    updateimg = Image.open("images/expenseupdate.jpg")
    updateimg = updateimg.resize((200, 100))
    updatebtn = ImageTk.PhotoImage(updateimg)
    
    updatebutton = tk.Button(expense_frame, image=updatebtn, command=mycommand, borderwidth=0)
    updatebutton_window = expense_canvas.create_window(275,170, anchor='nw', window=updatebutton)

    searchimg = Image.open("images/expensesearch.jpg")
    searchimg = searchimg.resize((200, 100))
    searchbtn = ImageTk.PhotoImage(searchimg)
    
    searchbutton = tk.Button(expense_frame, image=searchbtn, command=mycommand, borderwidth=0)
    searchbutton_window = expense_canvas.create_window(45,260, anchor='nw', window=searchbutton)

    deleteimg = Image.open("images/expensedelete.jpg")
    deleteimg = deleteimg.resize((230, 120))
    deletebtn = ImageTk.PhotoImage(deleteimg)
    
    deletebutton = tk.Button(expense_frame, image=deletebtn, command=mycommand, borderwidth=0)
    deletebutton_window = expense_canvas.create_window(280,285, anchor='nw', window=deletebutton)

    viewimg = Image.open("images/expenseview.jpg")
    viewimg = viewimg.resize((170, 70))
    viewbtn = ImageTk.PhotoImage(viewimg)
    
    viewbutton = tk.Button(expense_frame, image=viewbtn, command=mycommand, borderwidth=0)
    viewbutton_window = expense_canvas.create_window(95,375, anchor='nw', window=viewbutton)

    expense_frame.pack()

def group_page():
    global groupimg
    global addbtn
    global updatebtn
    global searchbtn
    global deletebtn
    global viewbtn

    group_frame = tk.Frame(main_frame)

    group_canvas = tk.Canvas(group_frame, width=550,height=500, highlightbackground='black', highlightthickness=2)
    group_canvas.pack(fill='both',expand=True)

    image = Image.open("images/grouppage.jpg")
    image = image.resize((550, 500))

    groupimg = ImageTk.PhotoImage(image)
    group_canvas.create_image(0,0, image=groupimg, anchor='nw')

    addimg = Image.open("images/groupadd.jpg")
    addimg = addimg.resize((180, 90))
    addbtn = ImageTk.PhotoImage(addimg)
    
    addbutton = tk.Button(group_frame, image=addbtn, command=add_user, borderwidth=0)
    addbutton_window = group_canvas.create_window(80,150, anchor='nw', window=addbutton)
    
    updateimg = Image.open("images/groupupdate.jpg")
    updateimg = updateimg.resize((200, 100))
    updatebtn = ImageTk.PhotoImage(updateimg)
    
    updatebutton = tk.Button(group_frame, image=updatebtn, command=mycommand, borderwidth=0)
    updatebutton_window = group_canvas.create_window(275,170, anchor='nw', window=updatebutton)

    searchimg = Image.open("images/groupsearch.jpg")
    searchimg = searchimg.resize((200, 100))
    searchbtn = ImageTk.PhotoImage(searchimg)
    
    searchbutton = tk.Button(group_frame, image=searchbtn, command=mycommand, borderwidth=0)
    searchbutton_window = group_canvas.create_window(45,260, anchor='nw', window=searchbutton)

    deleteimg = Image.open("images/groupdelete.jpg")
    deleteimg = deleteimg.resize((230, 120))
    deletebtn = ImageTk.PhotoImage(deleteimg)
    
    deletebutton = tk.Button(group_frame, image=deletebtn, command=mycommand, borderwidth=0)
    deletebutton_window = group_canvas.create_window(280,285, anchor='nw', window=deletebutton)

    viewimg = Image.open("images/groupview.jpg")
    viewimg = viewimg.resize((170, 70))
    viewbtn = ImageTk.PhotoImage(viewimg)
    
    viewbutton = tk.Button(group_frame, image=viewbtn, command=mycommand, borderwidth=0)
    viewbutton_window = group_canvas.create_window(95,375, anchor='nw', window=viewbutton)

    belongsbutton = tk.Button(group_frame, text='Manage Belongingness to Group', font=('Fixedsys'), fg='white', bg='black',command=gotobelongs, borderwidth=5)
    belongsbutton_window = group_canvas.create_window(275,420, anchor='nw', window=belongsbutton)

    group_frame.pack()

def belongs_to_page():
    global belongsimg

    belongs_frame = tk.Frame(main_frame)

    belongs_canvas = tk.Canvas(belongs_frame, width=550,height=500, highlightbackground='black', highlightthickness=2)
    belongs_canvas.pack(fill='both',expand=True)

    image = Image.open("images/background.png")
    image = image.resize((550, 500))

    belongsimg = ImageTk.PhotoImage(image)
    belongs_canvas.create_image(0,0, image=belongsimg, anchor='nw')

    backbutton = tk.Button(belongs_frame, text='Back', font=('Fixedsys'), fg='white', bg='black',command=goback, borderwidth=5)
    backbutton_window = belongs_canvas.create_window(275,420, anchor='nw', window=backbutton)

    belongs_frame.pack()

def gotobelongs():
    delete_pages()
    belongs_to_page()

def goback():
    delete_pages()
    group_page()

def indicate(lb, page):
    hide_indicators()
    lb.config(bg='#fffbf5')
    delete_pages()
    page()

def hide_indicators():
    home_indicate.config(bg='#111')
    user_indicate.config(bg='#111')
    expense_indicate.config(bg='#111')
    group_indicate.config(bg='#111')

def delete_pages():
    for frame in main_frame.winfo_children():
        frame.destroy()

options_frame = tk.Frame(root, bg='#111')

home_btn = tk.Button(options_frame, text='Home', font=('Fixedsys',15),
fg='#fffbf5', bd=0, bg='#111', command=lambda: indicate(home_indicate, home_page))

home_btn.place(x=55, y=130)

home_indicate = tk.Label(options_frame, text='',bg='#111')
home_indicate.place(x=3, y=120, width=5, height=40)

user_btn = tk.Button(options_frame, text='Manage Users', font=('Fixedsys',15),
fg='#fffbf5', bd=0, bg='#111', command=lambda: indicate(user_indicate, user_page))

user_btn.place(x=25, y=180)

user_indicate = tk.Label(options_frame, text='',bg='#111')
user_indicate.place(x=3, y=170, width=5, height=40)

expense_btn = tk.Button(options_frame, text='Manage Expenses', font=('Fixedsys',15),
fg='#fffbf5', bd=0, bg='#111',command=lambda: indicate(expense_indicate, expense_page) )

expense_btn.place(x=10,y=230)

expense_indicate = tk.Label(options_frame, text='',bg='#111')
expense_indicate.place(x=3, y=220, width=5, height=40)

group_btn = tk.Button(options_frame, text='Manage Group', font=('Fixedsys',15),
fg='#fffbf5', bd=0, bg='#111', command=lambda: indicate(group_indicate, group_page))

group_btn.place(x=23, y=280)

group_indicate = tk.Label(options_frame, text='',bg='#111')
group_indicate.place(x=3, y=270, width=5, height=40)

options_frame.pack(side=tk.LEFT)
options_frame.pack_propagate(False)
options_frame.configure(width=150,height=500)

main_frame = tk.Frame(root, highlightbackground='black', highlightthickness=2)

fullpic = Image.open("images/background.png")
fullpic = fullpic.resize((550, 500))

realbg = ImageTk.PhotoImage(fullpic)

fullbg1 = tk.Label(main_frame, image=realbg)
fullbg1.place(x=0,y=0, relwidth=1, relheight=1)

main_frame.pack(side=tk.LEFT)
main_frame.pack_propagate(False)
main_frame.configure(height=500, width=700)

root.mainloop()