import json
from .account import Account

class Storage:
    def __init__(self, filename="accounts.json"):
        self.filename = filename

    def load_accounts(self):
        accounts = {}
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                for acc_num, acc_data in data.items():
                    accounts[acc_num] = Account(
                        acc_data['account_number'],
                        acc_data['pin'],
                        acc_data['balance']
                    )
        except FileNotFoundError:
            pass  # No accounts file yet
        except json.JSONDecodeError:
            print(f"Warning: Could not decode JSON from {self.filename}. Starting with empty accounts.")
        return accounts

    def save_accounts(self, accounts):
        data = {
            acc_num: {
                'account_number': account.account_number,
                'pin': account.pin,
                'balance': account.balance
            }
            for acc_num, account in accounts.items()
        }
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)
