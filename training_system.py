import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# DATABASE CONNECTION
# Imperative: step-by-step instructions to connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Boogey2005###",
    database="training_system"
)
cursor = conn.cursor()

# LOGIN FUNCTION
def login():
    # Imperative: get user input from GUI fields
    user = username_entry.get()
    pwd = password_entry.get()

    # Declarative: SQL query describes WHAT data we want (not how to get it)
    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s",(user,pwd))

    # Imperative: decision making using conditional
    if cursor.fetchone():
        login_window.destroy()
        dashboard()
    else:
        messagebox.showerror("Login Failed","Wrong credentials")

# DASHBOARD
def dashboard():

    # Imperative: creating GUI window step-by-step
    root = tk.Tk()
    root.title("Training System (DEMO)")
    root.geometry("1000x600")
    root.configure(bg="#0f172a")

    # SIDEBAR UI (Imperative)
    sidebar = tk.Frame(root,bg="#020617",width=200)
    sidebar.pack(side="left",fill="y")

    tk.Label(sidebar,text="Training\nSystem",
             bg="#020617",fg="white",
             font=("Segoe UI",20,"bold")).pack(pady=30)

    # Imperative: logout logic
    def logout():
        root.destroy()
        login_screen()

    tk.Button(sidebar,text="Logout",
              bg="#ef4444",fg="white",
              width=15,command=logout).pack(pady=10)

    # MAIN AREA UI (Imperative)
    main = tk.Frame(root,bg="#0f172a")
    main.pack(fill="both",expand=True)

    tk.Label(main,text="Trainee Management Dashboard (DEMO)",
             bg="#0f172a",fg="white",
             font=("Segoe UI",22,"bold")).pack(pady=10)

    # FORM INPUTS (Imperative)
    form = tk.Frame(main,bg="white")
    form.pack(padx=20,pady=10,fill="x")

    tk.Label(form,text="Name",bg="white").grid(row=0,column=0,padx=10,pady=10)
    name_entry = tk.Entry(form,width=30)
    name_entry.grid(row=0,column=1)

    tk.Label(form,text="Course",bg="white").grid(row=0,column=2)
    course_entry = tk.Entry(form,width=30)
    course_entry.grid(row=0,column=3)

    # SEARCH FIELD (Imperative UI)
    tk.Label(main,text="Search",bg="#0f172a",fg="white").pack()
    search_entry = tk.Entry(main,width=40)
    search_entry.pack()

    # TABLE (Imperative UI creation)
    table_frame = tk.Frame(main,bg="white")
    table_frame.pack(padx=20,pady=10,fill="both",expand=True)

    cols=("ID","Name","Course")
    table = ttk.Treeview(table_frame,columns=cols,show="headings")

    for c in cols:   # Imperative loop to set table headings
        table.heading(c,text=c)
        table.column(c,anchor="center")

    scroll = ttk.Scrollbar(table_frame,command=table.yview)
    table.configure(yscrollcommand=scroll.set)

    table.pack(side="left",fill="both",expand=True)
    scroll.pack(side="right",fill="y")

    # STATUS BAR (Imperative UI)
    status = tk.Label(main,text="",bg="#020617",fg="white")
    status.pack(fill="x")

    # FUNCTIONS

    def refresh():
        # Imperative: clear table row by row
        for r in table.get_children():
            table.delete(r)

        # Declarative: SQL describes WHAT data to retrieve
        cursor.execute("SELECT * FROM trainees")
        rows = cursor.fetchall()

        # Imperative: loop to insert rows into GUI table
        for row in rows:
            table.insert("",tk.END,values=row)

        # Imperative: update status text
        status.config(text=f"Total Records: {len(rows)}")

    def add():
        # Declarative: SQL INSERT defines WHAT to store
        cursor.execute("INSERT INTO trainees(name,course) VALUES(%s,%s)",
                       (name_entry.get(),course_entry.get()))
        conn.commit()  # Imperative: apply changes
        refresh()

    def delete():
        sel = table.selection()

        # Imperative: conditional logic
        if sel:
            id = table.item(sel[0])["values"][0]

            # Declarative: SQL DELETE describes WHAT to remove
            cursor.execute("DELETE FROM trainees WHERE id=%s",(id,))
            conn.commit()
            refresh()

    def update():
        sel = table.selection()

        # Imperative: conditional logic
        if sel:
            id = table.item(sel[0])["values"][0]

            # Declarative: SQL UPDATE describes WHAT to change
            cursor.execute("UPDATE trainees SET name=%s,course=%s WHERE id=%s",
                           (name_entry.get(),course_entry.get(),id))
            conn.commit()
            refresh()

    def fill(e):
        sel = table.selection()

        # Imperative: conditional + updating UI fields
        if sel:
            v = table.item(sel[0])["values"]
            name_entry.delete(0,tk.END)
            course_entry.delete(0,tk.END)
            name_entry.insert(0,v[1])
            course_entry.insert(0,v[2])

    def search(e):
        text = search_entry.get()

        # Imperative: clear table
        for r in table.get_children():
            table.delete(r)

        # Declarative: SQL LIKE query describes WHAT to search
        cursor.execute("SELECT * FROM trainees WHERE name LIKE %s",(f"%{text}%",))

        # Imperative: loop to display results
        for row in cursor.fetchall():
            table.insert("",tk.END,values=row)

    # Event binding (Imperative)
    table.bind("<<TreeviewSelect>>",fill)
    search_entry.bind("<KeyRelease>",search)

    # BUTTONS (Imperative UI)
    btn = tk.Frame(main,bg="#0f172a")
    btn.pack()

    tk.Button(btn,text="Add",bg="#22c55e",fg="white",width=12,command=add).grid(row=0,column=0,padx=5)
    tk.Button(btn,text="Update",bg="#3b82f6",fg="white",width=12,command=update).grid(row=0,column=1,padx=5)
    tk.Button(btn,text="Delete",bg="#ef4444",fg="white",width=12,command=delete).grid(row=0,column=2,padx=5)

    refresh()
    root.mainloop()

# LOGIN SCREEN
def login_screen():
    global login_window, username_entry, password_entry

    # Imperative: building login UI step-by-step
    login_window = tk.Tk()
    login_window.title("Login")
    login_window.geometry("350x250")
    login_window.configure(bg="#0f172a")

    tk.Label(login_window,text="Training System Login",
             bg="#0f172a",fg="white",
             font=("Segoe UI",18,"bold")).pack(pady=20)

    username_entry = tk.Entry(login_window,width=25)
    username_entry.pack(pady=5)

    password_entry = tk.Entry(login_window,width=25,show="*")
    password_entry.pack(pady=5)

    tk.Button(login_window,text="Login",
              bg="#22c55e",fg="white",
              width=15,command=login).pack(pady=15)

    login_window.mainloop()

login_screen()