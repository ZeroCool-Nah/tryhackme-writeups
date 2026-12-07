# 4-Digit PIN Brute Force Simulator

## Description
This Python program simulates a brute-force attack on a 4-digit PIN.

The program tries every possible PIN from `0000` to `9999` until it finds the correct one. It then displays:
- The cracked PIN
- Number of attempts
- Time taken to crack the PIN

## Features
- Simulates a brute-force attack
- Tests every 4-digit PIN combination
- Counts the number of attempts
- Measures the execution time

## Requirements
- Python 3.x

## How to Run

1. Open a terminal or command prompt.
2. Navigate to the project folder.
3. Run the program:

```bash
python PIN_CRACK.py
```

## Example Output

```
========================================
      PIN Brute Force
========================================
Trying PIN: 0000
Trying PIN: 0001
...
Here We GO! PIN Cracked!
PIN : 6834
Attempts    : 6835
Time Taken  : 0.1234 seconds
```

## Note
This project is for learning purposes only. It demonstrates how a brute-force attack works against a simple 4-digit PIN.
