from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from bank_atm.atm import ATM
from bank_atm.account import Account

app = FastAPI()
atm = ATM()

# Pydantic models for request bodies
class AccountCreate(BaseModel):
    account_number: str
    pin: str
    initial_balance: float = 0.0

class CardInsert(BaseModel):
    account_number: str

class PinEntry(BaseModel):
    pin: str

class Transaction(BaseModel):
    amount: float

@app.post("/account/add")
def add_account(account_data: AccountCreate):
    if account_data.account_number in atm.accounts:
        raise HTTPException(status_code=400, detail="Account number already exists")
    new_account = Account(account_data.account_number, account_data.pin, account_data.initial_balance)
    atm.add_account(new_account)
    return {"message": "Account added successfully", "account_number": new_account.account_number}

@app.post("/atm/insert_card")
def insert_card(card_data: CardInsert):
    if atm.insert_card(card_data.account_number):
        return {"message": f"Card inserted for account {card_data.account_number}"}
    raise HTTPException(status_code=404, detail="Account not found")

@app.post("/atm/enter_pin")
def enter_pin(pin_data: PinEntry):
    if not atm.current_account:
        raise HTTPException(status_code=400, detail="No card inserted")
    if atm.enter_pin(pin_data.pin):
        return {"message": "PIN verified successfully"}
    raise HTTPException(status_code=401, detail="Incorrect PIN")

@app.get("/atm/balance")
def check_balance():
    if not atm.current_account:
        raise HTTPException(status_code=400, detail="No active session (card not inserted or PIN not verified)")
    balance = atm.check_balance()
    return {"account_number": atm.current_account.account_number, "balance": balance}

@app.post("/atm/deposit")
def deposit(transaction_data: Transaction):
    if not atm.current_account:
        raise HTTPException(status_code=400, detail="No active session")
    if transaction_data.amount <= 0:
        raise HTTPException(status_code=400, detail="Deposit amount must be positive")
    if atm.deposit(transaction_data.amount):
        return {"message": "Deposit successful", "new_balance": atm.check_balance()}
    raise HTTPException(status_code=500, detail="Deposit failed unexpectedly")

@app.post("/atm/withdraw")
def withdraw(transaction_data: Transaction):
    if not atm.current_account:
        raise HTTPException(status_code=400, detail="No active session")
    if transaction_data.amount <= 0:
        raise HTTPException(status_code=400, detail="Withdrawal amount must be positive")
    if atm.check_balance() < transaction_data.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")
    if atm.withdraw(transaction_data.amount):
        return {"message": "Withdrawal successful", "new_balance": atm.check_balance()}
    raise HTTPException(status_code=500, detail="Withdrawal failed unexpectedly")

@app.post("/atm/logout")
def logout():
    if not atm.current_account:
        raise HTTPException(status_code=400, detail="No active session to logout from")
    account_number = atm.current_account.account_number
    atm.logout()
    return {"message": f"Logged out from account {account_number}"}

# Add a default account for testing if the accounts.json is empty
@app.on_event("startup")
async def startup_event():
    if not atm.accounts:
        print("No accounts found. Creating a default account for API testing.")
        atm.add_account(Account("11112222", "0000", 1000.00))
        print("Default account '11112222' with PIN '0000' and balance 1000.00 created.")

