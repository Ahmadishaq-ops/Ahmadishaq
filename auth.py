# Password Authentication System
# Built by Ahmad Ishaq

# User database (username: password)
users = {
    "ahmad": "mypassword123",
    "admin": "adminpass456"
}

# Admin email (for alerts)
ADMIN_EMAIL = "Ahmadishaq20049@gmail.com"

# Max login attempts before lockout
MAX_ATTEMPTS = 3

# Track failed attempts per user
failed_attempts = {}
locked_accounts = {}
def send_admin_alert(username):
    print(f"\n🚨 ALERT: Account '{username}' has been locked due to too many failed attempts.")
    print(f"📧 Alert sent to: {ADMIN_EMAIL}\n")

def login():
    username = input("Enter username: ")
    
    # Check if account is locked
    if username in locked_accounts:
        print(f"\n❌ Account '{username}' is locked. Too many failed attempts.")
        verify_identity(username)
        return
    
    password = input("Enter password: ")
    
    # Check if username exists and password is correct
    if username in users and users[username] == password:
        print(f"\n✅ Welcome {username}! Login successful.")
        failed_attempts[username] = 0
    else:
        # Wrong password - track the failure
        failed_attempts[username] = failed_attempts.get(username, 0) + 1
        remaining = MAX_ATTEMPTS - failed_attempts[username]
        
        if failed_attempts[username] >= MAX_ATTEMPTS:
            locked_accounts[username] = True
            print(f"\n❌ Too many failed attempts. Account '{username}' is now LOCKED.")
            send_admin_alert(username)
        else:
            print(f"\n❌ Wrong username or password. {remaining} attempt(s) remaining.")
def verify_identity(username):
    print("\n🔐 Account locked. Answer this security question to unlock:")
    answer = input("What city were you born in? ").strip().lower()
    
    if answer == "milwaukee":
        print(f"\n✅ Identity verified! Account '{username}' has been unlocked.")
        del locked_accounts[username]
        failed_attempts[username] = 0
    else:
        print("\n❌ Wrong answer. Account remains locked. Contact admin.")

def main():
    print("=" * 40)
    print("   PASSWORD AUTHENTICATION SYSTEM")
    print("      Built by Ahmad Ishaq")
    print("=" * 40)
    
    while True:
        print("\n1. Login")
        print("2. Exit")
        choice = input("\nChoose an option: ")
        
        if choice == "1":
            login()
        elif choice == "2":
            print("\nGoodbye!")
            break
        else:
            print("\n❌ Invalid option. Try again.")

# Run the program
main()
