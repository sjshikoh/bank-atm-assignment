import unittest
from bank_atm.account import Account

class TestAccount(unittest.TestCase):
    def setUp(self):
        self.account = Account("12345", "6789", 100.0)

    def test_initialization(self):
        self.assertEqual(self.account.account_number, "12345")
        self.assertEqual(self.account.pin, "6789")
        self.assertEqual(self.account.balance, 100.0)

    def test_deposit(self):
        self.assertTrue(self.account.deposit(50.0))
        self.assertEqual(self.account.balance, 150.0)
        self.assertFalse(self.account.deposit(-10.0))
        self.assertEqual(self.account.balance, 150.0)

    def test_withdraw(self):
        self.assertTrue(self.account.withdraw(30.0))
        self.assertEqual(self.account.balance, 70.0)
        self.assertFalse(self.account.withdraw(100.0))  # Insufficient funds
        self.assertEqual(self.account.balance, 70.0)
        self.assertFalse(self.account.withdraw(-20.0))
        self.assertEqual(self.account.balance, 70.0)
        self.assertTrue(self.account.withdraw(70.0)) # Withdraw all
        self.assertEqual(self.account.balance, 0.0)
        self.assertFalse(self.account.withdraw(0.0)) # Withdraw zero
        self.assertEqual(self.account.balance, 0.0)


    def test_check_balance(self):
        self.assertEqual(self.account.check_balance(), 100.0)

    def test_verify_pin(self):
        self.assertTrue(self.account.verify_pin("6789"))
        self.assertFalse(self.account.verify_pin("1111"))

if __name__ == '__main__':
    unittest.main()
