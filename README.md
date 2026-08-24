# 🔐 Password Strength Checker

A Python-based **Password Strength Checker and Secure Password Hashing System** that evaluates password strength using multiple security checks, provides improvement feedback, applies a **Gatekeeper rule**, and securely hashes accepted passwords using **Argon2id**.

The project also includes a **common password detection system** and a separate **Argon2id password verification program** for testing whether a password matches a previously generated hash.

---

## 📌 Overview

Weak passwords are one of the most common security risks in applications.

This project demonstrates how a password can be evaluated before being accepted for secure storage.

The system checks different characteristics of a password, including:

* Password length
* Uppercase characters
* Lowercase characters
* Numbers
* Special characters
* Common passwords
* Repeated characters

After calculating the password strength score, the **Gatekeeper** decides whether the password is strong enough to proceed to the hashing stage.

Passwords that pass the Gatekeeper are securely hashed using **Argon2id**.

---

## 🎯 Objectives

The main objectives of this project are:

* Build a password-strength evaluation system.
* Identify weak and commonly used passwords.
* Provide useful feedback to improve weak passwords.
* Implement a Gatekeeper security mechanism.
* Prevent weak passwords from reaching the hashing stage.
* Learn how Argon2id password hashing works.
* Demonstrate password verification using an Argon2id hash.

---

## ✨ Features

### 🔍 Password Strength Checking

The program evaluates passwords based on multiple security conditions.

### 🚫 Common Password Detection

The project uses `common_password_list.py` to identify passwords that are commonly used and therefore easier to guess.

### 🔁 Repeated Character Detection

The system detects excessive repetition of the same character and provides feedback to the user.

### 💡 Security Feedback

When a password does not satisfy a particular requirement, the program displays feedback explaining how it can be improved.

### 🚪 Gatekeeper Rule

The Gatekeeper determines whether the password is allowed to proceed to the hashing stage.

### 🔐 Argon2id Hashing

Passwords that pass the Gatekeeper are hashed using the Argon2id password-hashing algorithm.

### ✅ Password Verification

The `test.py` program verifies whether an entered password matches a previously generated Argon2id hash.

---

## 🔎 Password Validation

The password checker evaluates several characteristics.

| Security Check         | Description                                       |
| ---------------------- | ------------------------------------------------- |
| 📏 Length              | Checks whether the password has sufficient length |
| 🔠 Uppercase           | Checks for uppercase letters                      |
| 🔡 Lowercase           | Checks for lowercase letters                      |
| 🔢 Number              | Checks for numeric characters                     |
| 🔣 Special Character   | Checks for special characters                     |
| 🚫 Common Password     | Checks against the common password list           |
| 🔁 Repeated Characters | Detects excessive repeated characters             |

The program calculates a score based on the implemented validation rules.

---

## 📊 Password Strength

The password is classified based on its calculated score.

```text
Password
    │
    ▼
┌──────────────────────┐
│ Password Validation  │
└──────────┬───────────┘
           │
           ▼
     Calculate Score
           │
           ▼
┌──────────────────────┐
│     Gatekeeper       │
└──────────┬───────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
   Reject       Pass
     │           │
     │           ▼
     │       Argon2id
     │        Hashing
     │           │
     ▼           ▼
   Stop       Hash
```

The Gatekeeper ensures that passwords that do not meet the required security threshold are rejected before hashing.

---

# 🚪 Gatekeeper Mechanism

The **Gatekeeper** is an important security component of this project.

Instead of immediately hashing every password, the program first checks whether the password meets the minimum strength requirement.

### Gatekeeper Logic

```python
if score >= 3:
    print("\nPassword passed the Gatekeeper.")
    return True
else:
    print("\nPassword rejected by Gatekeeper.")
    print("Reason:")
    for item in feedback:
        print("-", item)
    return False
```

### Why Use a Gatekeeper?

The Gatekeeper provides a separate decision layer between:

**Password Validation → Password Hashing**

This makes the workflow easier to understand and prevents passwords that fail the required validation criteria from proceeding to the hashing stage.

---

# 🚫 Common Password Detection

The project contains a dedicated file:

```text
common_password_list.py
```

This file contains a collection of commonly used passwords.

The main password checker uses this collection to identify passwords that are frequently used and therefore potentially easier to guess.

### Workflow

```text
User enters password
        ↓
Check common password list
        ↓
Is it a common password?
        │
    ┌───┴───┐
    ▼       ▼
   YES      NO
    │        │
    ▼        ▼
 Reject    Continue
             │
             ▼
      Strength Checking
```

This provides an additional security layer beyond simply checking character types.

---

# 🔐 Argon2id Password Hashing

After a password passes the Gatekeeper, the project uses **Argon2id** to generate a secure password hash.

The project uses the Python `argon2-cffi` library.

### Example Hash

```text
$argon2id$v=19$m=65536,t=3,p=4$...
```

An Argon2id hash contains information such as:

* Algorithm
* Version
* Memory cost
* Time cost
* Parallelism
* Salt
* Password hash

The original password is not stored directly.

> ⚠️ This project is educational. A production authentication system should use a carefully designed password-storage and account-management architecture.

---

# 🧪 Password Verification — `test.py`

The project includes a separate file:

```text
test.py
```

This file is specifically used to **verify a password against an Argon2id hash generated by the main program**.

It does **not** perform the password-strength checking again.

Instead, it demonstrates how password verification works after a hash has already been generated.

### Verification Workflow

```text
Argon2id Hash
      │
      ▼
Enter Hash
      │
      ▼
Enter Password
      │
      ▼
Argon2id Verification
      │
 ┌────┴─────┐
 ▼          ▼
Correct   Incorrect
 │          │
 ▼          ▼
Success   Access Denied
```

### How It Works

The program:

1. Creates an Argon2 `PasswordHasher`.
2. Takes the previously generated hash as input.
3. Takes a password to test.
4. Uses Argon2id verification to compare the entered password with the stored hash.
5. Displays whether the password is correct or incorrect.

### Run the Verification Program

```bash
python test.py
```

The program asks for:

```text
enter the hash code generated:
Enter your password to test:
```

If the password is correct:

```text
Success! Password is CORRECT.
```

If the password is incorrect:

```text
Access Denied! Password is INCORRECT.
```

---

# 📁 Project Structure

```text
password-strength-checker/
│
├── passward-strength-check.py
├── common_password_list.py
├── test.py
└── README.md
```

## 📌 File Details

### `passward-strength-check.py`

The **main program** of the project.

It handles:

* Password input
* Password validation
* Strength scoring
* Common-password detection
* Repeated-character detection
* Security feedback
* Gatekeeper decision
* Argon2id password hashing

---

### `common_password_list.py`

Contains the collection of commonly used passwords.

The main program imports this list to detect passwords that are considered common or weak.

---

### `test.py`

Used for **Argon2id password verification**.

It takes:

* A previously generated Argon2id hash
* A password entered by the user

and verifies whether the password matches the hash.

---

### `README.md`

Contains the documentation for the project.

---

# ⚙️ Requirements

* Python 3.x
* `argon2-cffi`

---

# 📥 Installation

## 1. Install Python

Download Python from the official Python website:

[Python Downloads](https://www.python.org/downloads/?utm_source=chatgpt.com)

Verify the installation:

```bash
python --version
```

---

## 2. Clone the Repository

```bash
git clone https://github.com/pavanhalapeti1613-tech/password-strength-checker.git
```

---

## 3. Navigate to the Project

```bash
cd password-strength-checker
```

---

## 4. Install Required Library

Install `argon2-cffi`:

```bash
python -m pip install argon2-cffi
```

---

# ▶️ Running the Project

## Run the Password Strength Checker

```bash
python passward-strength-check.py
```

Enter a password when prompted.

The program will:

```text
Password Input
      ↓
Validation
      ↓
Strength Score
      ↓
Feedback
      ↓
Gatekeeper
      ↓
Argon2id Hash
```

---

## 🔐 Run Password Verification

After generating a hash, run:

```bash
python test.py
```

Enter the generated hash and the password you want to verify.

---

# 💻 Example Workflow

```text
Enter your password:
        ↓
Check password requirements
        ↓
Check common password list
        ↓
Check repeated characters
        ↓
Calculate score
        ↓
Display feedback
        ↓
Gatekeeper decision
        ↓
 ┌───────────────┐
 │ Score < 3     │
 └───────┬───────┘
         ↓
      REJECT

OR

 ┌───────────────┐
 │ Score >= 3    │
 └───────┬───────┘
         ↓
   Gatekeeper PASS
         ↓
     Argon2id
         ↓
    Generate Hash
```

---

# 🧪 Testing Workflow

The project separates **password strength checking** from **password verification**.

### Stage 1 — Strength Checking

Run:

```bash
python passward-strength-check.py
```

The program checks the password and generates an Argon2id hash if it passes the Gatekeeper.

### Stage 2 — Hash Verification

Copy the generated hash and run:

```bash
python test.py
```

Enter:

1. The generated Argon2id hash.
2. The password you want to verify.

The program then reports whether the password matches the hash.

---

# 🛡️ Security Concepts Demonstrated

This project demonstrates several fundamental cybersecurity concepts:

* Password complexity
* Password strength scoring
* Input validation
* Common-password detection
* Repeated-character detection
* Security feedback
* Gatekeeper-based validation
* Password hashing
* Argon2id
* Password verification
* Secure password-storage concepts

---

# 🧠 Learning Outcomes

By completing this project, I learned how to:

* Build a password-strength checker using Python.
* Use conditional statements for security validation.
* Use regular expressions for password checking.
* Detect commonly used passwords.
* Detect repeated characters.
* Calculate a password security score.
* Implement a Gatekeeper decision mechanism.
* Generate Argon2id password hashes.
* Verify passwords against Argon2id hashes.
* Understand the difference between hashing and verification.
* Organize a cybersecurity project into multiple Python files.

---

# 🚀 Future Improvements

Possible improvements for future versions include:

* [ ] Add password entropy calculation.
* [ ] Add a larger breached-password database.
* [ ] Add detection for sequential patterns such as `123456`.
* [ ] Add keyboard-pattern detection.
* [ ] Add a graphical user interface.
* [ ] Add a visual password-strength meter.
* [ ] Add automated unit tests.
* [ ] Add secure password generation.
* [ ] Improve password feedback.
* [ ] Add configurable password policies.

---

# 🔒 Security Note

This project is intended for **educational and cybersecurity learning purposes**.

The password checker demonstrates fundamental security concepts, but it should not be considered a complete production-ready authentication system.

For real-world applications, password storage should be implemented using established authentication practices, secure configuration, protected databases, rate limiting, and appropriate account-security controls.

---

# 👨‍💻 Author

## Pavan V Halapeti

Electronics and Communication Engineering Student

### Interests

* 🔐 Cybersecurity
* 🐍 Python
* 🤖 Artificial Intelligence
* 🌐 Networking
* 💻 Web Development
* 📡 Electronics & Communication

---

# ⭐ Repository

If you find this project useful, consider giving it a ⭐ on GitHub.

**GitHub Repository:**

[Password Strength Checker — GitHub Repository](https://github.com/pavanhalapeti1613-tech/password-strength-checker?utm_source=chatgpt.com)

---

## 📜 License

This project is intended for educational purposes and can be used as a learning reference for understanding basic password security, hashing, and verification concepts.
