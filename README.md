# 🔐 Login & Signup System (Python)

A simple **Login & Signup System** developed in **Python** using **Tkinter** for the graphical user interface and **MySQL** as the database. The application allows users to create new accounts, securely log in, and stores passwords using **bcrypt hashing** for improved security.

---

## 📌 Features

- 🔑 User Registration (Sign Up)
- 👤 Secure User Login
- 🔒 Password Hashing using bcrypt
- 🗄️ MySQL Database Integration
- 🖥️ User-Friendly GUI with Tkinter
- ✅ Duplicate Username & Email Validation
- 📋 Displays Registered Users After Successful Login

---

## 🛠️ Technologies Used

- Python 3.x
- Tkinter
- MySQL
- mysql-connector-python
- bcrypt

---

## 📂 Project Structure

```
Login_Signup_sys_py/
│
├── Login & Signup System/
│   ├── login_signup_sys.py      # Main Python application
│   └── login_signup_db.sql      # Database file
│
├── README.md
└── .gitignore
```

---

## 📸 Application Workflow

1. User enters their details.
2. New users can create an account using the **Sign Up** option.
3. Passwords are encrypted using **bcrypt** before storing.
4. Existing users can log in using their credentials.
5. After successful authentication, the application displays the list of registered users.

---

## ⚙️ Requirements

Install the required Python packages before running the project.

```bash
pip install mysql-connector-python bcrypt
```

---

## 🗃️ Database Setup

### Step 1

Open **MySQL Workbench** or any MySQL client.

### Step 2

Create a new database.

```sql
CREATE DATABASE login_system;
```

### Step 3

Import the provided SQL file:

```
login_signup_db.sql
```

### Step 4

Update the database credentials inside:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_PASSWORD",
    "database": "login_system"
}
```

---

## ▶️ How to Run

Clone the repository:

```bash
git clone https://github.com/your-username/Login_Signup_sys_py.git
```

Navigate to the project folder:

```bash
cd Login_Signup_sys_py
```

Run the application:

```bash
python "Login & Signup System/login_signup_sys.py"
```

---

## 🔒 Security Features

- Passwords are never stored in plain text.
- Uses **bcrypt** hashing.
- Duplicate username/email protection.
- Basic input validation.
- Secure password verification during login.

---

## 📖 Learning Objectives

This project demonstrates:

- Python GUI Development
- Tkinter Widgets
- MySQL Database Connectivity
- CRUD Operations
- User Authentication
- Password Encryption
- Exception Handling

---

## 🚀 Future Improvements

- Forgot Password
- Email Verification
- OTP Authentication
- Password Strength Indicator
- Show/Hide Password Option
- User Profile Management
- Remember Me Feature
- Dark Mode UI
- Admin Dashboard
- Login Activity Logs

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 📄 License

This project is created for educational and learning purposes. Feel free to use and modify it.

---

## ⭐ Support

If you found this project helpful, consider giving it a **Star ⭐** on GitHub.

---

## 👨‍💻 Author

**Rahul Kulkarni**

GitHub: https://github.com/your-github-username
