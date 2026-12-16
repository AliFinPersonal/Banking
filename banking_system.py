customers = [
    {
        "name": "Colin",
        "pin": 4895,
        "balance": 1000
    },
    {
        "name": "Cat",
        "pin": 9724,
        "balance": 5000
    },
    {
        "name": "Nadia",
        "pin": 6782,
        "balance": 50
    },
    {
        "name": "Alison",
        "pin": 9867,
        "balance": 10000
    }
]
# Welcome Message

print("Welcome to the Bank of Python!")

# Ask for pin
# check they have added the correct pin number
# If wrong, keep asking until a valid PIN is entered9724
# Once matched, welcome them by name

current_customer = None

while current_customer is None:
    # Ask the user to type their PIN
    pin_input = input("Please enter your PIN: ")

# check if the entered PIN matches any customer's PIN
    for customer in customers:
        if str(customer["pin"]) == pin_input:
            current_customer = customer


    # If no match is found give an error message and ask for the PIN again
    if current_customer is None:
        print("Incorrect PIN. Please try again.")

# Once matched, greet them by name
print(f"Hello {current_customer['name']}!")

# Display the menu options
while True:
    print("1. Check balance")
    print("2. Make a withdrawal")
    print("3. Contact customer service")
    print("4. Change PIN")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")
# Check balance
    if choice == "1":
        print(f"Your current balance is: £{current_customer['balance']}")
# Make a withdrawal
    elif choice == "2":
        amount = int(input("How much would you like to withdraw?: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
        elif amount > current_customer["balance"]:
            print("Insufficient funds.")
        else:
            current_customer["balance"] -= amount
            print(f"Withdrawal successful. New balance £{current_customer['balance']}")
# Contact customer service
    elif choice == "3":
        print("Contact Customer Services:")
        print("Email: customerservice@bankofpython.com")
        print("Phone: 0330 123 4567")
#Change PIN
    elif choice == "4":
        while True:
            new_PIN = int(input("Enter a new 4-digit PIN: "))
            if new_PIN < 1000 or new_PIN > 9999:
                print("Re-enter, PIN must be a 4-digit number")
            else:
                current_customer["pin"] = new_PIN
                print("PIN updated successfully.")
                break
# Exit
    elif choice == "5":
        print("Thank you for banking with us. Goodbye!")
        break
    else:
        print("Invalid option. Please choose 1-5") 
