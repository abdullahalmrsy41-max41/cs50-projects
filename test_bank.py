from bank_account import bankaccount
import pytest

@pytest.fixture
def account():
    return bankaccount(100)

def test_balance(account):
    assert account.balance == 100
def test_deposit(account):
    
    account.deposit(50)
    assert account.balance == 150
def test_deposit_invalid():
    account = bankaccount(100)
    result = account.deposit(-20)
    assert result == "Deposit amount must be positive."
def test_withdraw(account):
    account.withdraw(30)
    assert account.balance == 70
def test_withdraw_invalid():
    account = bankaccount(100)
    result = account.withdraw(150)
    assert result == "Invalid withdrawal amount."
def test_transaction_history(account):
    account.deposit(50)
    account.withdraw(30)
    expected_history = [("deposit", 50), ("withdraw", 30)]
    assert account.transaction_history == expected_history
def test_get_balance(account):
    assert account.get_balance() == 100
    account.deposit(50)
    assert account.get_balance() == 150
    account.withdraw(30)
    assert account.get_balance() == 120    