# --------------------------------------------------------------------------------------------------

class Account:
    """
    A class to represent a bank account. SavingsAccount and CheckingAccount inherit from this class.
    1. account_number: Unique identifier for the account.
    2. owner: Name of the account holder.
    3. balance: Current balance of the account.
    4. interest_rate: Interest rate applicable to the account, stored as a decimal number, displayed as a percent..
    """
    def __init__(self, account_number:int, owner:str, balance:float, interest_rate:float = 0.00):

        self.__account_number:int = account_number
        self.__owner:str = owner
        self.__balance: float = balance
        self.__interest_rate:float = interest_rate
        self.__account_type:str|None = None

    # property getters

    @property
    def account_number(self):
        return self.__account_number

    @property
    def owner(self):
        return self.__owner

    @property
    def balance(self):
        return self.__balance

    @property
    def interest_rate(self):
        return self.__interest_rate

    @property
    def account_type(self):
        return self.__account_type

    # property setters

    @account_number.setter
    def account_number(self, value:int):
        self.__account_number = value

    @owner.setter
    def owner(self, value: str):
        self.__owner = value

    @balance.setter
    def balance(self, value:float):
        self.__balance = value

    @interest_rate.setter
    def interest_rate(self, value:float):
        self.__interest_rate = value

    @account_type.setter
    def account_type(self, value:str):
        self.__account_type = value

    # methods

    def deposit(self, amount: float):

        if amount <= 0:
            status = "Deposit amount must be positive"
            #  raise ValueError("Deposit amount must be positive")
        else:
            self.balance += amount
            status = f"Deposited ${amount:.2f}. balance: {self.balance:.2f}"

        return status

    def withdraw(self, amount):

        if amount > self.balance:
            status = "Insufficient funds"
        elif amount <= 0:
            status = "Withdrawal amount must be positive"
        else:
            self.balance -= amount
            status = "Withdrew ${amount:.2f}. balance: ${account.balance:.2f}"

        return status

    def calculate_interest(self):
        return self.balance * self.interest_rate

    def add_interest(self, interest:float=0.0):
        self.balance += interest

    def __str__(self):
        return f'Account #{str(self.account_number)}\nOwner: {self.owner}\nbalance: ${self.balance:.2f}\n' \
            f'Type: {self.account_type}\nInterest Rate: {self.interest_rate * 100}%'

# --------------------------------------------------------------------------------------------------

class CheckingAccount(Account):
    def __init__(self, account_number:int, owner:str, balance:float, interest_rate:float=0.01):
        super().__init__(account_number, owner, balance, interest_rate)

        self.account_type = 'Checking'

# --------------------------------------------------------------------------------------------------

class SavingsAccount(Account):
    def __init__(self, account_number:int, owner:str, balance:float, interest_rate:float=0.02):
        super().__init__(account_number, owner, balance, interest_rate)

        self.account_type = 'Savings'

# --------------------------------------------------------------------------------------------------