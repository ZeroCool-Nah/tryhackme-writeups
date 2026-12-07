import time

# Secret PIN (stored as a string to preserve leading zeros)
SECRET_PIN = "6834"


def brute_force():
    print("========================================")
    print("      PIN Brute Force")
    print("========================================")

    attempts = 0
    start = time.time()

    # Try every PIN from 0000 to 9999
    for number in range(10000):

        guess = str(number).zfill(4)   # Converts the number into a 4-digit PIN (decimal integer)
        attempts += 1

        print(f"Trying PIN: {guess}")

        if guess == SECRET_PIN:

            end = time.time()

            print("\nHere We GO! PIN Cracked!")
            print(f"PIN : {guess}")
            print(f"Attempts    : {attempts}")
            print(f"Time Taken  : {end - start:.4f} seconds")

            return


# Start the program
brute_force()