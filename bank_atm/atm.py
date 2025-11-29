from .account import Account
from .storage import Storage

class ATM:
    def __init__(self, bank_name="My Bank ATM", storage_filename="accounts.json"):
        self.bank_name = bank_name
        self.storage = Storage(storage_filename)
        self.accounts = self.storage.load_accounts()
        self.current_account = None

    def add_account(self, account: Account):
        self.accounts[account.account_number] = account
        self.storage.save_accounts(self.accounts)

    def insert_card(self, account_number):
        if account_number in self.accounts:
            self.current_account = self.accounts[account_number]
            return True
        else:
            self.current_account = None
            return False

    def enter_pin(self, pin):
        if self.current_account and self.current_account.verify_pin(pin):
            return True
        self.current_account = None  # Reset if PIN is wrong
        return False

    def deposit(self, amount):
        if self.current_account:
            success = self.current_account.deposit(amount)
            if success:
                self.storage.save_accounts(self.accounts)
            return success
        return False

    def withdraw(self, amount):
        if self.current_account:
            success = self.current_account.withdraw(amount)
            if success:
                self.storage.save_accounts(self.accounts)
            return success
        return False

    def check_balance(self):
        if self.current_account:
            return self.current_account.check_balance()
        return None

    def logout(self):
        self.current_account = None
