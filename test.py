from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher()

# Paste your first hash here
stored_hash = input("enter the hash code generated: ")

# Test typing the password
entered_password = input("Enter your password to test: ")

try:
    ph.verify(stored_hash, entered_password)
    print("\nSuccess! Password is CORRECT.")
except VerifyMismatchError:
    print("\nAccess Denied! Password is INCORRECT.")