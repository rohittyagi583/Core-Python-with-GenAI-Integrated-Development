import time

# Correct PIN stored in system
CORRECT_PIN = "1234"

# Maximum allowed attempts
MAX_ATTEMPTS = 3

# Log file name
LOGFILE = "pin_history.log"

attempts = 0

while attempts < MAX_ATTEMPTS:
    user_pin = input("Enter your ATM PIN: ")
    attempts += 1

    # Open log file in append mode
    with open(LOGFILE, "a") as log:
        timestamp = time.ctime()

        if user_pin == CORRECT_PIN:
            print("PIN accepted. Access granted.")
            log.write(f"{timestamp} - validpin - User entered: {user_pin}\n")
            break

        else:
            print("Invalid PIN.")
            log.write(f"{timestamp} - invalidpin - User entered: {user_pin}\n")

# If user exceeded attempts
if attempts == MAX_ATTEMPTS and user_pin != CORRECT_PIN:
    print("Your ATM PIN is blocked due to too many invalid attempts.")
    with open(LOGFILE, "a") as log:
        timestamp = time.ctime()
        log.write(f"{timestamp} - pinblocked - User exceeded attempts\n")
