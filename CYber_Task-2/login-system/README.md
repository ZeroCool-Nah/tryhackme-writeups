# Python Login System

## Description
This Python program is a simple login system.

Users enter a username and password. If the credentials are correct, the user logs in successfully. If the wrong password is entered five times, the account is locked for one minute before another login attempt is allowed.

## Features
- User login with username and password
- Stores user credentials in a dictionary
- Tracks failed login attempts
- Locks the account after 5 failed attempts
- Displays a countdown until the account is unlocked

## Requirements
- Python 3.x

## How to Run

1. Open a terminal or command prompt.
2. Navigate to the project folder.
3. Run the program:

```bash
python login-system.py
```

## Example Output

```
Username: nahu
Password: 1234

Login Successful!
```

If the wrong password is entered multiple times:

```
Invalid username or password.
Attempt 5 of 5

Login Failed!
Too many unsuccessful login attempts.
Your account has been locked for 1 minute.
```

## Note
This project is created for educational purposes to demonstrate how a basic login system works using Python, including password verification and temporary account locking.
