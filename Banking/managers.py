from Banking.accounts import SavingsAccount, CheckingAccount

# --------------------------------------------------------------------------------------------------
class AccountManager:

    def __init__(self):

        self.__accounts: list = []
        self.__last_account_number: int = 1000

    @property
    def accounts(self):
        return self.__accounts

    @property
    def last_account_number(self):
        return self.__last_account_number

    @property
    def money_bag(self):
        return self.__money_bag

    @property
    def check_mark(self):
        return self.__check_mark

    @last_account_number.setter
    def last_account_number(self, value:int):
        self.__last_account_number = value

    # Methods

    def add_account(self, owner_name: str, account_type: str, initial_deposit: float = 0.0):
        new_account_number: int = self.get_next_account_number()

        if account_type == 'savings':
            account = SavingsAccount(new_account_number, owner_name, initial_deposit)
        else:  # checking
            account = CheckingAccount(new_account_number, owner_name, initial_deposit)

        self.accounts.append(account)

        return account

    def find_account(self, account_number: int):
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def get_count(self):
        return len(self.accounts)

    def get_next_account_number(self):
        self.last_account_number = next_account_number = self.last_account_number + 1
        return next_account_number

# --------------------------------------------------------------------------------------------------

class BankManager():
    def __init__(self):

        self.message_manager = MessageManager()
        self.account_manager = AccountManager()
        self.last_account_number = 1000
        self.menu = '\n[1] Create [2] Deposit [3] Withdraw [4] Interest [5] View [6] List All [7] Exit'

        self.money_bag = "\U0001F4B0"
        self.check_mark = "\U00002713"

    def create_account(self):       # choice was '1'
        owner_name = input("Owner name: ")
        self.message_manager.std_out("Types: savings, checking")
        account_type = input("Account type: ").lower()

        if account_type not in ['savings', 'checking']:
            self.message_manager.warn("Invalid account type. Next time, please choose 'Savings' or 'Checking'", prefix_new_line = True)
        else:
            initial_deposit = float(input("Initial deposit (Enter for $0): "))

            if initial_deposit < 0:
                self.message_manager.warn("Negative deposits are not allowed", prefix_new_line=True)
                return
            else:
                account = self.account_manager.add_account(owner_name, account_type, initial_deposit)
                self.message_manager.std_out(self.check_mark + f" Account created! Number: {account.account_number}", prefix_new_line=True)

    def list_all_accounts(self):
        accounts = self.account_manager.accounts

        if len(accounts) == 0:
            self.message_manager.inform("No accounts found", prefix_new_line=True, postfix_new_line=True)

        else:
            border = "=" * 60
            self.message_manager.std_out(f"{border}\nALL ACCOUNTS\n{border}", prefix_new_line=True)

        for account in accounts:
            self.message_manager.std_out(str(account), prefix_new_line=True)

    def take_action(self, choice:int):
        if choice == 1:
            self.create_account()
        else:
            if len(self.account_manager.accounts) == 0:
                self.message_manager.inform("No accounts found.")
                return

            self.list_all_accounts()
            if choice != 6:
                account_number = int(input("\nAccount number: "))
                account = self.account_manager.find_account(account_number)
                if not account:
                    self.message_manager.warn("Account not found")
                    return
                else:
                    if choice == 2:
                        amount = float(input("Deposit amount: $"))
                        if amount <= 0:
                            self.message_manager.warn("Deposit amount must be positive.")
                            return

                        account.deposit(amount)
                        self.message_manager.inform(self.check_mark + f" Deposited ${amount:.2f}. Balance: ${account.balance:.2f}")
                    if choice == 3:
                        amount = float(input("Withdraw amount: $"))
                        if amount <= 0:
                            self.message_manager.warn("Withdrawal amount must be positive.")
                            return
                        elif amount > account.balance:
                            self.message_manager.warn("Insufficient funds for this withdrawal")
                            return
                        else:
                            account.withdraw(amount)
                            self.message_manager.std_out(
                                self.check_mark + f" Withdrew ${amount:.2f}. Balance: ${account.balance:.2f}")
                    elif choice == 4:
                        interest_amount = account.calculate_interest()
                        account.add_interest(interest_amount)
                        self.message_manager.std_out(
                        self.check_mark + f" Added: ${interest_amount:.2f} interest. New balance: ${account.balance:.2f}")

                    elif choice == 5:
                        self.message_manager.std_out(account, prefix_new_line=True)
            else:
                if choice != 6:
                    self.message_manager.warn("Invalid choice. Please select a valid option from the menu.")

    def run(self):
        is_running:bool = True

        while is_running:
            self.message_manager.std_out(self.menu)
            choice = int(input("Choose (1-7): "))

            if choice == 7:
                is_running = False
            else:
                self.take_action(choice)

        self.message_manager.std_out("Thanks for banking with us! " + self.money_bag, prefix_new_line=True)

# --------------------------------------------------------------------------------------------------

class MessageManager:

    def inform(self, msg:str, prefix_new_line: bool = False, postfix_new_line:bool=False):
        self.std_out(f"{msg}.", prefix_new_line, postfix_new_line)

    def std_out(self, msg:str, prefix_new_line: bool = False, postfix_new_line:bool=False):
        prefix = "\n" if prefix_new_line else ""
        postfix = "\n" if postfix_new_line else ""
        print( f"{prefix}{msg}{postfix}")

    def warn(self, msg:str, prefix_new_line: bool = False, postfix_new_line:bool=False):
        self.std_out(f"Warning: {msg}!", prefix_new_line, postfix_new_line)

