import datetime

# User database with ghost names and initial data
users_db = {
    'Kofi Antwi': {
        'pin': '1234',
        'balance': 500.00,
        'transactions': [],
    },
    'Alexandria De Great Fosu': {
        'pin': '4199',
        'balance': 5200.00,
        'transactions': [],
    },
    'Geoerge Asiedu': {
        'pin': '5678',
        'balance': 1500.00,
        'transactions': [],
    },
    'Afia Asantewaa': {
        'pin': '9012',
        'balance': 75.00,
        'transactions': [],
    },
    'Kofi Asiamah': {
        'pin': '3456',
        'balance': 2500.00,
        'transactions': [],
    },
    'Vera Pomaa': {
        'pin': '8953',
        'balance': 5000000.00,
        'transactions': [],
    },
    'Gifty Dannah': {
        'pin': '8653',
        'balance': 6450.00,
        'transactions': [],
    }
}

def main():
    while True:
        """This code runs first and calls the rest of the functions"""
        # This is the User Authentication section
        user_name = input("Please enter your name: ").strip() # The strip functions checks for edge cases were the user types a space before or after their name
        pin = input("Input your pin number: ")

        if user_name in users_db and users_db[user_name]['pin'] == pin:
            print("\nWelcome, {user_name}!")
            current_user = users_db[user_name]
            break
        else:
            print("Invalid name or PIN. Please try again.")

    while True:
        choice = show_menu()
        if choice == '1':
            check_balance(current_user)
        elif choice == '2':
            deposit_money(current_user)
        elif choice == '3':
            withdraw_money(current_user)
        elif choice == '4':
            show_transaction_history(current_user)
        elif choice == '5':
            print("Get out of here!")
            break
        else:
            print("Invalid choice. Please select a number from the menu.")

if __name__ == '__main__':
    main()
