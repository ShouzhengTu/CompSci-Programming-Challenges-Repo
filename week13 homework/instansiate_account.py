import accounts
import time
from datetime import date
from utilities import alert


class Transactions():

    def __init__(self, sender_name, amount, type, recipient_name=None):
        self._date = date.today()
        self._sender = sender_name
        self._recipient = recipient_name
        self._amount = amount
        self._type = type

    def __str__(self, me):

        if me == self._recipient:
            str = f"{self._date} {self._sender} {self._type} {self._amount:.2f} to you"
        else:
            str = f"{self._date} you {self._type} {self._amount:.2f}"
            if self._type == "transfer":
                str += f" to {self._recipient}"

        return str

    def log_format(self):
        log = [
            self._date,
            self._sender,
            self._type,
            self._recipient,
        ]
        return log


class BankAccount:

    def __init__(self, forename, surname, password, origin_stamp, accountType, starting_balance=0, history=None):
        self._forename = forename
        self._surname = surname
        self._balance = starting_balance
        self._accountType = accountType
        if len(history) < 5:
            self._transactionHistory = [Transactions(*entry) for entry in history]
        else:
            self._transactionHistory = [Transactions(*history[h]) for h in range(-1, -6)]
        self._newtransactionHistory = None
        self._origin_stamp = origin_stamp
        self._next_interest_at = origin_stamp

    def get_forename(self):
        return self._forename

    def set_forename(self, newname):
        legacyname = self.fullname()
        self._forename = newname
        self.save(legacyname,self.fullname())
        return self._forename

    def get_surname(self):
        return self._surname

    def set_surname(self, newname):
        legacyname = self.fullname()
        self._surname = newname
        self.save(legacyname,self.fullname())
        return self._surname

    def fullname(self):
        return self._forename + " " + self._surname

    def get_balance(self):
        return self._balance

    def _withdraw(self, amount, internal):
        if self._balance >= amount:
            self._balance = round(self._balance - amount, 2)
            if internal == False:
                self._newtransactionHistory = Transactions(self.fullname(), int(amount), "withdraw")
        else:
            alert("Insufficient funds")
            return False

        alert(f"Account Balance: {self._balance}")
        self.save(self._forename + " " + self._surname)

    def auth_withdraw(self, amount, internal=False):
        return self._withdraw(amount, internal)

    def deposit(self, amount, internal=False):
        self._balance += amount

        if internal == False:
            self._newtransactionHistory = Transactions(self.fullname(), int(amount), "deposit")
            alert(f"Account Balance:{self._balance}")

        self.save(self._forename + " " + self._surname)

    def transactions(self, recipient, amount):
        status = self.auth_withdraw(amount, True)
        if status == False:
            return
        recipient.deposit(amount, True)

        self._newtransactionHistory = Transactions(self.fullname(), int(amount), "transfer", recipient.fullname())
        recipient._newtransactionHistory = Transactions(self.fullname(), int(amount), "transfer", recipient.fullname())

        self.save(self._forename + " " + self._surname)
        recipient.save(recipient.fullname())

    def get_profile(self):
        self._print_profile()

    def _print_profile(self):
        print("----------------------")
        print("Forename:", self._forename)
        print("Surname:", self._surname)
        print("Balance:", self._balance)
        print("Account Type:", self._accountType)
        print("----------------------")

    def get_transaction_history(self):
        return self._transactionHistory

    def calc_interest(self, now):
        while now >= self._next_interest_at:
            self._balance = round(self._balance * (1 + self._interest), 2)
            self._next_interest_at += 10
            self.save(self._forename + " " + self._surname)

    def save(self, name,currentname=None):
        accounts.open_accounts[name]["Forename"] = self._forename
        accounts.open_accounts[name]["Surname"] = self._surname
        accounts.open_accounts[name]["Balance"] = self._balance
        if currentname is not None:
            accounts.open_accounts[currentname] = accounts.open_accounts.pop(name)

        if self._newtransactionHistory is not None:
            if self._newtransactionHistory not in accounts.open_accounts[name]["History"]:
                accounts.open_accounts[name]["History"].append(self._newtransactionHistory.log_format())
                self._transactionHistory.append(self._newtransactionHistory)
                self._newtransactionHistory = None


class savings_Account(BankAccount):

    def __init__(self, forename, surname, password, origin_stamp, accountType, starting_balance=0, interest_rate=0.04,
                 history=None):
        super().__init__(forename, surname, password, origin_stamp, accountType, starting_balance, history)
        self._interest = interest_rate
        self._withdrawtimestamp = 0

    def _withdraw(self, amount, internal=False):
        if int(time.time() - self._withdrawtimestamp) > 30:
            self._withdrawtimestamp = time.time()
            if self._balance >= amount:
                self._balance = round(self._balance - amount, 2)
                if internal == False:
                    self._newtransactionHistory = Transactions(self.fullname(), int(amount), "withdraw")
            else:
                alert("Insufficient funds")
                return False
        else:
            alert("Withdraw Limit Exceeded Unable to Withdraw From Savings")
            return False

        alert(f"Account Balance: {self._balance}")
        self.save(self.fullname())
        return None


class current_account(BankAccount):

    def __init__(self, forename, surname, password, origin_stamp, accountType, starting_balance=0, interest_rate=0.015,
                 history=None):
        super().__init__(forename, surname, password, origin_stamp, accountType, starting_balance, history)
        self._interest = interest_rate