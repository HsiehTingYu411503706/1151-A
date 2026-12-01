class Account:

    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = int(balance)

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def check_balance(self):
        return self.balance


def main():
    parts = input().split()
    acc_num = parts[0]
    init_balance = int(parts[1])
    account = Account(acc_num, init_balance)

    n = int(input().strip())
    for _ in range(n):
        cmd_parts = input().split()
        action = cmd_parts[0]
        amount = int(cmd_parts[1])

        if action == "deposit":
            account.deposit(amount)
        elif action == "withdraw":
            if account.withdraw(amount):
                print("Success")
            else:
                print("Insufficient funds")

    print(f"Final Balance: {account.check_balance()}")


if __name__ == "__main__":
    main()
