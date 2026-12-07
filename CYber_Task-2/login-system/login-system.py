from datetime import datetime, timedelta
import time


# Stored User Credentials in dictionary

users = {
    "nahu": "1234",
    "abel": "abcd",
    "biniyam": "pass123",
    "gedion": "123abcd"
}


# Variables

failed_attempts = 0
MAX_ATTEMPTS = 5
LOCK_DURATION = 1      # minutes
lock_until = None


# Login System

while True:

    # Check if account is locked
    if lock_until is not None:

        while datetime.now() < lock_until:
            remaining = lock_until - datetime.now()
            seconds = int(remaining.total_seconds())

            minutes = seconds // 60
            secs = seconds % 60

            print(
                f"\r🔒 Account is locked. Please wait {minutes:02}:{secs:02}",
                end="",
                flush=True
            )
                
            time.sleep(1)

        print("\r✅ Lock period has ended. You may log in again. ")

        # Lock has expired
        print("\nLock period has ended.")
        print("You may log in again.\n")

        failed_attempts = 0
        lock_until = None

 
    username = input("Username: ")
    password = input("Password: ")

    # Check credentials
    if username in users and users[username] == password:

        print("\nLogin Successful!")
        break

    else:

        failed_attempts += 1

        print("\nInvalid username or password.")
        print(f"Attempt {failed_attempts} of {MAX_ATTEMPTS}")

        # Lock after 5 failed attempts
        if failed_attempts == MAX_ATTEMPTS:

            print("\nLogin Failed!")
            print("Too many unsuccessful login attempts.")
            print("Your account has been locked for 1 minute.")

            lock_until = datetime.now() + timedelta(minutes=LOCK_DURATION) 
