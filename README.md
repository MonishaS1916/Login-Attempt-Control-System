# 🔐 Login Attempt Control System

A Python-based Login Attempt Control System that enhances user authentication by limiting failed login attempts, securely storing passwords using **SHA-256 hashing**, and temporarily locking login access after multiple unsuccessful attempts. This project demonstrates fundamental cybersecurity concepts such as authentication, password security, and brute-force attack prevention.

---

## 🚀 Features

- 👤 User Registration
- 🔑 Secure Password Hashing using SHA-256
- 🔐 User Authentication
- 🚫 Maximum of 3 Login Attempts
- ⏳ Temporary Account Lock (30 Seconds)
- 📁 Local Credential Storage
- 🖥️ Interactive Command-Line Interface

---

## 🛠️ Technologies Used

- Python 3
- hashlib (Built-in)
- time (Built-in)
- os (Built-in)

> No external libraries are required.

---

## 📂 Project Structure

```
Login-Attempt-Control-System/
│
├── login_attempt_control.py
├── users.txt
├── README.md
└── requirements.txt
```

---

## ⚙️ How It Works

### Step 1: User Registration

The user creates a username and password.

- The password is converted into a **SHA-256 hash**.
- The hashed password is stored in `users.txt`.

Example:

```
monisha|9f86d081884c7d659a2fe...
```

---

### Step 2: User Login

The user enters their username and password.

The system:

- Checks whether the username exists.
- Hashes the entered password.
- Compares it with the stored password hash.

If they match:

```
✅ Login Successful!
```

---

### Step 3: Failed Login Attempts

If the password is incorrect:

- The system decreases the remaining attempts.
- Displays the number of attempts left.

Example:

```
❌ Incorrect Credentials

Attempts Left: 2
```

---

### Step 4: Account Lock

After **3 consecutive failed login attempts**, the system temporarily locks login access for **30 seconds**.

Example:

```
🔒 Too many failed attempts!

Try again after 30 seconds.
```

---

## ▶️ How to Run

### Clone the Repository

```bash
git clone https://github.com/your-username/Login-Attempt-Control-System.git
```

### Navigate to the Project Folder

```bash
cd Login-Attempt-Control-System
```

### Run the Program

```bash
python login_attempt_control.py
```

or

```bash
py login_attempt_control.py
```

---

## 💻 Example

### Main Menu

```
====== LOGIN ATTEMPT CONTROL SYSTEM ======

1. Register
2. Login
3. Exit

Enter Choice:
```

---

### Register a User

**Input**

```
1

Username:
monisha

Password:
Cyber123
```

**Output**

```
✅ Registration Successful!
```

---

### Successful Login

**Input**

```
Username:
monisha

Password:
Cyber123
```

**Output**

```
✅ Login Successful!
```

---

### Failed Login

**Input**

```
Username:
monisha

Password:
wrongpassword
```

**Output**

```
❌ Incorrect Credentials

Attempts Left: 2
```

---

### Account Locked

**Output**

```
🔒 Too many failed attempts!

Try again after 30 seconds.
```

---

## 🔒 Security Concepts Used

- Password Hashing (SHA-256)
- Authentication
- Brute-Force Attack Prevention
- Login Attempt Limiting
- Secure Credential Storage
- Account Lock Mechanism

---

## 📌 Applications

- User Authentication Systems
- Secure Login Modules
- Educational Cybersecurity Projects
- Basic Access Control Systems
- Identity Verification Demonstrations

---

## 📚 Learning Outcomes

By completing this project, you will gain practical knowledge of:

- Python File Handling
- User Authentication
- Password Hashing
- Cryptographic Functions
- Brute-Force Protection
- Cybersecurity Best Practices
- Exception Handling

---

## 🚀 Future Enhancements

- Password Masking using `getpass`
- Password Strength Validation
- Forgot Password Feature
- Email OTP Verification
- Multi-Factor Authentication (MFA)
- SQLite/MySQL Database Integration
- Login Activity Logging
- Admin Dashboard
- CAPTCHA Verification
- Password Reset Functionality

---

## ⚠️ Disclaimer

This project is developed for **educational purposes only**. It demonstrates the implementation of secure authentication practices using Python and should not be used as a production-ready authentication system without additional security measures.

---

## 👩‍💻 Author

**Monisha S**

Bachelor of Engineering – Computer Science and Engineering (Cybersecurity)

RMK College of Engineering and Technology

---

## ⭐ If you found this project useful, consider giving it a Star ⭐ on GitHub!
