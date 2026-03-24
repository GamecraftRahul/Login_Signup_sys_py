import tkinter as tk
from tkinter import messagebox
import mysql.connector
from mysql.connector import Error
import bcrypt

# ---------------------- DATABASE CONFIG ----------------------
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',       # Change to your MySQL username
    'password': 'RAHUL123',  # Change to your MySQL password
    'database': 'login_system'
}

# ---------------------- DATABASE CONNECTION ----------------------
def create_connection():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        messagebox.showerror("Database Error", f"Error connecting to database:\n{e}")
        return None

# ---------------------- HASH PASSWORD IF NEEDED ----------------------
def ensure_hashed_password(password):
    try:
        # If password starts with $2b$ or $2a$, it's already hashed
        if password.startswith("$2b$") or password.startswith("$2a$"):
            return password.encode('utf-8')
        # Otherwise, hash it
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    except Exception:
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

# ---------------------- SIGN-UP FUNCTION ----------------------
def signup(username, email, password):
    if not username or not email or not password:
        messagebox.showwarning("Input Error", "All fields are required.")
        return False

    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                           (username, email, hashed_password))
            conn.commit()
            messagebox.showinfo("Success", "Account created successfully!")
            return True
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Username or Email already exists!")
            return False
        finally:
            cursor.close()
            conn.close()
    return False

# ---------------------- LOGIN FUNCTION ----------------------
def login(username, password):
    if not username or not password:
        messagebox.showwarning("Input Error", "All fields are required.")
        return False

    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM users WHERE username=%s", (username,))
        result = cursor.fetchone()
        if result:
            stored_password = result[0]

            # If stored password is not hashed, hash it now
            if not stored_password.startswith("$2b$") and not stored_password.startswith("$2a$"):
                hashed = bcrypt.hashpw(stored_password.encode('utf-8'), bcrypt.gensalt())
                # Update the database with hashed password
                cursor.execute("UPDATE users SET password=%s WHERE username=%s", (hashed, username))
                conn.commit()
                stored_password = hashed.decode('utf-8')

            stored_password_bytes = stored_password.encode('utf-8')

            if bcrypt.checkpw(password.encode('utf-8'), stored_password_bytes):
                cursor.execute("SELECT username FROM users")
                users = cursor.fetchall()
                cursor.close()
                conn.close()
                show_users_window(users, username)
                return True
            else:
                messagebox.showerror("Error", "Incorrect password!")
        else:
            messagebox.showerror("Error", "User not found!")
        cursor.close()
        conn.close()
    return False

# ---------------------- NEW WINDOW TO SHOW USERS ----------------------
def show_users_window(users, logged_in_user):
    user_window = tk.Toplevel()
    user_window.title(f"Welcome {logged_in_user}")
    user_window.geometry("300x300")

    tk.Label(user_window, text=f"Hello, {logged_in_user}", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(user_window, text="Other Users in the system:", font=("Arial", 12)).pack(pady=5)

    listbox = tk.Listbox(user_window, width=30)
    listbox.pack(pady=10)

    for user in users:
        if user[0] != logged_in_user:  # Exclude the logged-in user
            listbox.insert(tk.END, user[0])

    tk.Button(user_window, text="Close", command=user_window.destroy, bg="red", fg="white").pack(pady=10)

# ---------------------- GUI FUNCTIONS ----------------------
def open_signup_window():
    signup_window = tk.Toplevel(root)
    signup_window.title("Sign-Up")
    signup_window.geometry("350x250")

    tk.Label(signup_window, text="Username").pack(pady=5)
    entry_username = tk.Entry(signup_window, width=30)
    entry_username.pack(pady=5)

    tk.Label(signup_window, text="Email").pack(pady=5)
    entry_email = tk.Entry(signup_window, width=30)
    entry_email.pack(pady=5)

    tk.Label(signup_window, text="Password").pack(pady=5)
    entry_password = tk.Entry(signup_window, width=30, show="*")
    entry_password.pack(pady=5)

    tk.Button(signup_window, text="Sign Up",
              command=lambda: signup(entry_username.get(), entry_email.get(), entry_password.get()),
              bg="green", fg="white").pack(pady=10)

def open_login_window():
    login_window = tk.Toplevel(root)
    login_window.title("Login")
    login_window.geometry("350x200")

    tk.Label(login_window, text="Username").pack(pady=5)
    entry_login_username = tk.Entry(login_window, width=30)
    entry_login_username.pack(pady=5)

    tk.Label(login_window, text="Password").pack(pady=5)
    entry_login_password = tk.Entry(login_window, width=30, show="*")
    entry_login_password.pack(pady=5)

    tk.Button(login_window, text="Login",
              command=lambda: login(entry_login_username.get(), entry_login_password.get()),
              bg="blue", fg="white").pack(pady=10)

# ---------------------- MAIN WINDOW ----------------------
root = tk.Tk()
root.title("Login & Sign-Up System")
root.geometry("300x200")
root.resizable(False, False)

tk.Label(root, text="Welcome!", font=("Arial", 16, "bold")).pack(pady=20)
tk.Button(root, text="Sign-Up", width=15, command=open_signup_window, bg="green", fg="white").pack(pady=10)
tk.Button(root, text="Login", width=15, command=open_login_window, bg="blue", fg="white").pack(pady=10)

root.mainloop()
