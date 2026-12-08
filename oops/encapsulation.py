
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def set_balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance!")

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    # Withdraw method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            print("Withdrawal successful!")

    # Display method
    def display(self):
        print("Account Holder:", self.name)
        print("Current Balance:", self.__balance)


# Creating object
account1 = BankAccount("Divya", 10000)

# Display initial details
account1.display()

# Deposit money
account1.deposit(5000)

# Withdraw money
account1.withdraw(2000)

# Get balance
print("Final Balance:", account1.get_balance())

# Invalid deposit
account1.deposit(-500)
