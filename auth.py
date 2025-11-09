import bcrypt
import os

USER_DATA_FILE = "users.txt"

def user_exists(username):
    if not os.path.exists(USER_DATA_FILE):
        return False
    with open(USER_DATA_FILE, "r") as f:
        for line in f:
            stored_username = line.strip().split(",")[0]
            if stored_username == username:
                return True
    return False

def hash_password(plain_text_password):
#Encode the password to bytes (bcrypt requires byte strings)
  pass_bytes = plain_text_password.encode('utf-8')
#Generate a salt using bcrypt.gensalt()
  salt = bcrypt.gensalt()
#Hash the password using bcrypt.hashpw()
  hash_pass = bcrypt.hashpw(pass_bytes, salt)
#Decode the hash back to a string to store in a text file
  return hash_pass.decode('utf-8')

def verify_password(plain_text_password, hash_pass):
#Encode both the plaintext password and the stored hash to byte
    password_bytes = plain_text_password.encode('utf-8')
    hash_bytes = hash_pass.encode('utf-8')
#Use bcrypt.checkpw() to verify the password
    return bcrypt.checkpw(password_bytes, hash_bytes)

'''
test_password = "SecurePassword123"
hashed = hash_password(test_password)
print(f"Original password: {test_password}")
print(f"Hashed password: {hashed}")
print(f"Hash length: {len(hashed)} characters")

is_valid = verify_password(test_password, hashed)
print(f"\nVerification with correct password: {is_valid}")

is_invalid = verify_password("WrongPassword", hashed)
print(f"Verification with incorrect password: {is_invalid}")
'''

def register_user(username, password):
    if user_exists(username):
        print(f"Error: Username '{username}' already exists.")
        return
    hashed_password = hash_password(password)
    with open(USER_DATA_FILE, "a") as f:
        f.write(f'{username}, {hashed_password}\n')
    print(f"Success: User '{username}' registered successfully!")

def login_user(username, password):
    if not os.path.exists(USER_DATA_FILE):
        print("Error: No registered users found.")
        return False

    with open(USER_DATA_FILE, "r") as f:
        for line in f:
            user, hash = line.strip().split(",", 1)
            if user == username:
                if verify_password(password, hash.strip()):
                    print(f"Success: Welcome, {username}!")
                    return True
                else:
                    print(f"User '{username}' Invalid password.")
                    return False
    print("Error: Username not found.")
    return False

def validate_username(username):
    if len(username) < 3 or len(username) > 20:
        return (False, 'Username has to be between 3 and 20 characters')
    if not username.isalnum():
        return (False, 'Username can only have letters and numbers')
    return (True, '')

def validate_password(password):
    if len(password) < 6:
        return (False, 'Password must be at least 6 characters')
    if not any(c.isupper() for c in password):
        return (False, 'Password must contain at least one uppercase letter')
    if not any(c.islower() for c in password):
        return (False, 'Password must contain at least one lowercase letter')
    if not any(c.isdigit() for c in password):
        return (False, 'Password must contain at least one number')
    return (True, '')


def display_menu():
    """Displays the main menu options."""
    print("\n" + "=" * 50)
    print("  MULTI-DOMAIN INTELLIGENCE PLATFORM")
    print("  Secure Authentication System")
    print("=" * 50)
    print("\n[1] Register a new user")
    print("[2] Login")
    print("[3] Exit")
    print("-" * 50)

def main():
    """Main program loop."""
    print("\nWelcome to the Week 7 Authentication System!")

    while True:
        display_menu()
        choice = input("\nPlease select an option (1-3): ").strip()

        if choice == '1':
            # Registration flow
            print("\n--- USER REGISTRATION ---")
            username = input("Enter a username: ").strip()

            # Validate username
            is_valid, error_msg = validate_username(username)
            if not is_valid:
                print(f"Error: {error_msg}")
                continue

            if user_exists(username):
                print(f"Error: Username '{username}' already exists.")
                input("Press enter to return to main menu...")
                continue

            password = input("Enter a password: ").strip()
            # Validate password
            is_valid, error_msg = validate_password(password)
            if not is_valid:
                print(f"Error: {error_msg}")
                input("Press enter to return to main menu...")
                continue

            # Confirm password
            password_confirm = input("Confirm password: ").strip()
            if password != password_confirm:
                print("Error: Passwords do not match.")
                input("Press enter to return to main menu...")
                continue

            # Register the user
            register_user(username, password)
            input("Press enter to return to main menu...")

        elif choice == '2':
            # Login flow
            print("\n--- USER LOGIN ---")
            username = input("Enter your username: ").strip()
            password = input("Enter your password: ").strip()
            login_user(username, password)
            input("\nPress enter to return to main menu...")

        elif choice == '3':
                # Exit
            print("\nThank you for using the authentication system.")
            print("Exiting...")
            break

        else:
            print("\nError: Invalid option. Please select 1, 2, or 3.")
            input("Press enter to return to main menu...")

if __name__ == "__main__":
    main()