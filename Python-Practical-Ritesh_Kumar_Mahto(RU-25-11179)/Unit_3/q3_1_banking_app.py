# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application
from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # percent per annum (class variable)

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number     # protected
        self.holder = holder
        self.__balance = float(opening_balance)   # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---------- helpers ----------
    def _log(self, kind, amount, note=""):
        stamp = datetime.now().strftime("%H:%M:%S")
        self.history.append(f"[{stamp}] {kind:<12}{amount:>10.2f}  bal={self.__balance:.2f} {note}")

    @property
    def balance(self):                 # read-only access to private balance
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    # ---------- operations ----------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:        # overdraft protection
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self._log("TRANSFER-OUT", amount, f"to {other.account_number}")
        other._log("TRANSFER-IN", amount, f"from {self.account_number}")

    def add_interest(self):
        interest = self.__balance * BankAccount.interest_rate / 100 / 12   # one month
        self.__balance += interest
        self._log("INTEREST", interest)
        return interest

    def statement(self):
        print(f"\nAccount {self._account_number} | {self.holder} | Balance: {self.__balance:.2f}")
        for line in self.history:
            print("  " + line)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and 8 <= len(number) <= 12


accounts = {}


def get_account(prompt="Account number: "):
    num = input(prompt).strip()
    if num not in accounts:
        raise KeyError(f"No account found with number {num}.")
    return accounts[num]


def read_amount(prompt="Amount: "):
    return float(input(prompt))


def main():
    menu = ("\n1. Create account  2. Deposit  3. Withdraw  4. Transfer\n"
            "5. Statement  6. Add monthly interest  7. Change interest rate\n"
            "8. Bank summary  9. Exit")
    while True:
        print(menu)
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("New account number (8-12 digits): ").strip()
                if num in accounts:
                    raise ValueError("Account already exists.")
                name = input("Holder name: ").strip()
                acc = BankAccount(num, name, read_amount("Opening balance: "))
                accounts[num] = acc
                print("  Account created.")
            elif ch == "2":
                get_account().deposit(read_amount())
                print("  Deposit successful.")
            elif ch == "3":
                get_account().withdraw(read_amount())
                print("  Withdrawal successful.")
            elif ch == "4":
                src = get_account("From account: ")
                dst = get_account("To account: ")
                src.transfer(dst, read_amount())
                print("  Transfer successful.")
            elif ch == "5":
                get_account().statement()
            elif ch == "6":
                print(f"  Interest credited: {get_account().add_interest():.2f}")
            elif ch == "7":
                BankAccount.set_interest_rate(read_amount("New rate (%): "))
                print(f"  Rate is now {BankAccount.interest_rate}%")
            elif ch == "8":
                print(f"  Accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
                for a in accounts.values():
                    print(f"   {a.account_number} {a.holder:<12}{a.balance:>12.2f}")
            elif ch == "9":
                print("Goodbye!")
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
