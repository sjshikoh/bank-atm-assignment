import unittest
from unittest.mock import MagicMock, patch
from bank_atm.atm import ATM
from bank_atm.account import Account
from bank_atm.storage import Storage

class TestATM(unittest.TestCase):
    @patch('bank_atm.atm.Storage')
    def setUp(self, MockStorage):
        # Mock the Storage class
        self.mock_storage_instance = MockStorage.return_value
        self.mock_storage_instance.load_accounts.return_value = {
            "12345": Account("12345", "6789", 100.0),
            "54321": Account("54321", "9876", 500.0)
        }
        self.atm = ATM()

    def test_initialization(self):
        self.assertIsNotNone(self.atm)
        self.assertEqual(len(self.atm.accounts), 2)
        self.assertIsInstance(self.atm.accounts["12345"], Account)
        self.mock_storage_instance.load_accounts.assert_called_once()

    def test_add_account(self):
        new_account = Account("11111", "2222", 200.0)
        self.atm.add_account(new_account)
        self.assertEqual(len(self.atm.accounts), 3)
        self.assertIn("11111", self.atm.accounts)
        self.mock_storage_instance.save_accounts.assert_called_once()

    def test_insert_card(self):
        self.assertTrue(self.atm.insert_card("12345"))
        self.assertIsNotNone(self.atm.current_account)
        self.assertEqual(self.atm.current_account.account_number, "12345")
        self.assertFalse(self.atm.insert_card("99999")) # Non-existent account
        self.assertIsNone(self.atm.current_account) # current_account should be reset if invalid card

    def test_enter_pin(self):
        self.atm.insert_card("12345")
        self.assertTrue(self.atm.enter_pin("6789"))
        self.assertFalse(self.atm.enter_pin("0000")) # Incorrect PIN
        self.assertIsNone(self.atm.current_account) # Should reset on wrong PIN

    def test_deposit_with_card(self):
        self.atm.insert_card("12345")
        self.atm.enter_pin("6789")
        self.assertTrue(self.atm.deposit(50.0))
        self.assertEqual(self.atm.check_balance(), 150.0)
        self.mock_storage_instance.save_accounts.assert_called_once()

    def test_deposit_without_card(self):
        self.assertFalse(self.atm.deposit(50.0))
        self.assertIsNone(self.atm.current_account)

    def test_withdraw_with_card(self):
        self.atm.insert_card("12345")
        self.atm.enter_pin("6789")
        self.assertTrue(self.atm.withdraw(30.0))
        self.assertEqual(self.atm.check_balance(), 70.0)
        self.mock_storage_instance.save_accounts.assert_called_once()
        self.assertFalse(self.atm.withdraw(100.0)) # Insufficient funds
        self.assertEqual(self.atm.check_balance(), 70.0) # Balance should not change
        self.mock_storage_instance.save_accounts.assert_called_once() # Should not be called again

    def test_withdraw_without_card(self):
        self.assertFalse(self.atm.withdraw(30.0))
        self.assertIsNone(self.atm.current_account)

    def test_check_balance_with_card(self):
        self.atm.insert_card("12345")
        self.atm.enter_pin("6789")
        self.assertEqual(self.atm.check_balance(), 100.0)

    def test_check_balance_without_card(self):
        self.assertIsNone(self.atm.check_balance())

    def test_logout(self):
        self.atm.insert_card("12345")
        self.atm.enter_pin("6789")
        self.assertIsNotNone(self.atm.current_account)
        self.atm.logout()
        self.assertIsNone(self.atm.current_account)

if __name__ == '__main__':
    unittest.main()
