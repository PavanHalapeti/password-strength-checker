# 🔐 Pass World — Password Strength Checker & Argon2id Hasher

A Python CLI security tool that evaluates password strength against a 6-point criteria checklist, screens out known weak passwords, generates cryptographically secure random passwords on demand, and hashes approved passwords using **Argon2id**.

---

## ✨ Key Features

- **Common Password Blacklist Screening:** Checks user inputs (case-insensitively) against `common_password_list.py` and immediately blocks compromised or easily guessable passwords.
- **6-Point Strength Scoring System:** Evaluates passwords across six security rules:
  1. Minimum length of 8 characters
  2. At least one uppercase letter (`A–Z`)
  3. At least one lowercase letter (`a–z`)
  4. At least one numeric digit (`0–9`)
  5. At least one special character (`!@#$%^&*(),.?":{}|<>`)
  6. No character repeated 3 or more consecutive times
- **The Gatekeeper Rule:** Classifies passwords as **Weak** (`< 3/6`), **Medium** (`3–5/6`), or **Strong** (`6/6`). Any password scoring **3 or higher** passes the Gatekeeper; passwords scoring below 3 are rejected and will not be hashed.
- **Actionable Improvement Tips:** Displays tailored recommendations for every failed rule whenever a password scores below `6/6`.
- **Cryptographically Secure Password Generator:** Uses Python's `secrets` module and `SystemRandom().sample()` to generate a shuffled 16-character password containing uppercase, lowercase, digits, and punctuation if the user chooses not to enter their own.
- **Argon2id Hashing:** Hashes Gatekeeper-approved passwords using `argon2-cffi`'s `PasswordHasher` (defaulting to Argon2id).

---

## 🏗️ Project Structure

```text
password-strength-checker/
├── passward-strength-check.py   # Main CLI application, Gatekeeper logic & Argon2id hasher
└── common_password_list.py      # Module exporting the `common_passwords` collection
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**
- `argon2-cffi` library

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/PavanHalapeti/password-strength-checker.git](https://github.com/PavanHalapeti/password-strength-checker.git)
   cd password-strength-checker
   ```

2. **Install the required dependency:**
   ```bash
   pip install argon2-cffi
   ```

---

## 💻 Usage

Run the script from your terminal:

```bash
python passward-strength-check.py
```

### Option 1: Evaluate Your Own Password (`y`)

```text
=============================================
        ---welcome to Pass world---
=============================================

Do you have your own passward ?

(y/n): y

Enter your password: P@ss1234


------------------------------
Password Strength Result
------------------------------

Medium Password

Score: 5/6

Tips to make your password stronger:
- Add at least one special character.

Password passed the Gatekeeper.

Password is ready for secure hashing with Argon2id.

Password successfully hashed using Argon2id.

Hash: $argon2id$v=19$m=65536,t=3,p=4$...
```

### Option 2: Auto-Generate a Strong Password (`n`)

```text
Do you have your own passward ?

(y/n): n

Your randomly generated password is: k8#P2$vL9!xR4@wN


------------------------------
Password Strength Result
------------------------------

Strong Password

Score: 6/6

Password passed the Gatekeeper.

Password is ready for secure hashing with Argon2id.

Password successfully hashed using Argon2id.

Hash: $argon2id$v=19$m=65536,t=3,p=4$...
```

---

## 🛡️ Security Workflow

1. **Blacklist Check:** Rejects passwords matching `common_passwords` before scoring.
2. **Rule Evaluation & Feedback:** Scores the password out of `6` and prints specific tips if any check fails.
3. **Gatekeeper Enforcement:** Requires a minimum score of `3/6` before allowing cryptographic hashing; otherwise prompts the user to try again.
4. **Memory-Hard Hashing:** Uses `argon2.PasswordHasher()` to generate a salted Argon2id hash ready for secure storage.

---

## ⚠️ Disclaimer

This project is built strictly for **educational and learning purposes only**. The developer has no commercial or business intent associated with this software.

---

## 👨‍💻 Developer

- **Name:** Pavan Halapeti
- **GitHub:** [@PavanHalapeti](https://github.com/PavanHalapeti)
- **Institution:** Dr. Ambedkar Institute of Technology, Bengaluru
- **Location:** Bengaluru, Karnataka, India
