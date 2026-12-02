import re
import string
import secrets
from argon2 import PasswordHasher
from common_password_list import common_passwords 

# Initialize the Argon2 password hasher
ph = PasswordHasher()

def check_password_strength(password):
    score = 0
    feedback = []

    # Check for common password
    if password.lower() in common_passwords:
        print("Common password detected!")
        print("Please choose a different password.")
        return False

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")
        print("The password may undergo a brute-force attack.")
        return False

    # Check uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Check lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Check number
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Check special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Check repetition of characters
    if re.search(r"(.)\1{2,}", password):
        feedback.append("Avoid repeating the same character 3 or more times.")
    else:
        score += 1

    # Display result
    print("\n")
    print("-" * 30)
    print("Password Strength Result")
    print("-" * 30)
    if score == 6:
            print("\nStrong Password")
    elif score >= 3:
            print("\nMedium Password")
    else:
            print("\nWeak Password")
    
            print(f"\nScore: {score}/6")
    
# Show feedback for Medium/Weak passwords
    if feedback:
     print("\nTips to make your password stronger:")
    for item in feedback:
     print("-", item)
    
        # Gatekeeper decision
     if score >= 3:
      print("\nPassword passed the Gatekeeper.")
     return True
    else:
      print("\n-->Password rejected by Gatekeeper.")
      print("\n-->password will NOT be hashed.")
      print("\n-->Please try again with a stronger password.")
    return False
        
# Main Program
print("="*45)
print("        ---welcome to Pass world---")
print("="*45)
    
while True:
    
      print("\nDo you have your own passward ?")
    
      ans=input("\n(y/n): ").lower()
    
      while ans not in ("y", "n"):
            print("Invalid choice! Please enter y or n.")
            ans = input("(y/n): ").lower()
    
      if ans=="y":
        password = input("\nEnter your password: ")
    
      elif ans=="n":
         # Generate a random secure password
        characters = string.ascii_letters + string.digits + string.punctuation
    
        password = (
            secrets.choice(string.ascii_uppercase) +
            secrets.choice(string.ascii_lowercase) +
            secrets.choice(string.digits) +
            secrets.choice(string.punctuation) +
            ''.join(secrets.choice(characters) for _ in range(12))
        )
    
        password = ''.join(secrets.SystemRandom().sample(password, len(password)))
    
        print("\nYour randomly generated password is:", password)
    
      # passward hashoing part
      if check_password_strength(password):
    
        print("\nPassword is ready for secure hashing with Argon2id.")
    
        hashed_password = ph.hash(password)
    
        print("\nPassword successfully hashed using Argon2id.")
        print("\nHash:", hashed_password)
        print("\n")
        break