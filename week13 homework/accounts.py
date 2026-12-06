
import time
from instansiate_account import current_account,savings_Account
start = time.monotonic()

open_accounts = {

    "Reon Morita": {
        "Forename": "Reon", 
        "Surname": "Morita",
        "Password": "12345", 
        "Origin Date": start, 
        "Account Type": "Current", 
        "Balance": 100, 
        "Rate": 0.1,
        "History":[
            ["Reon Morita", 40, "deposit"],
            ["Reon Morita", 15.50, "withdraw"],
            ["Reon Morita", 25, "transfer", "Kiran Warnholz"],
            ["Michelle Hoon", 10, "transfer", "Reon Morita"],
        ]
        },

    "Kiran Warnholz": {
        "Forename": "Kiran", 
        "Surname": "Warnholz", 
        "Password": "12345", 
        "Origin Date": start, 
        "Account Type": "Savings", 
        "Balance": 1000, 
        "Rate": 0.5,
        "History":[
            ["Kiran Warnholz", 200, "deposit"],
            ["Kiran Warnholz", 50, "withdraw"],
            ["Johan Boudry", 75, "transfer", "Kiran Warnholz"],
            ["Kiran Warnholz", 30, "transfer", "Jasheer Iqbal"],
        ]
        },
        
    "Johan Boudry": {
        "Forename": "Johan", 
        "Surname": "Boudry", 
        "Password": "12345", 
        "Origin Date": start, 
        "Account Type": "Current", 
        "Balance": 100, 
        "Rate": 0.1,
        "History":[
            ["Johan Boudry", 60, "deposit"],
            ["Johan Boudry", 20, "withdraw"],
            ["Johan Boudry", 75, "transfer", "Kiran Warnholz"],
            ["Reon Morita", 12.50, "transfer", "Johan Boudry"],
        ]
        },
    "Jasheer Iqbal": {
        "Forename": "Jasheer", 
        "Surname": "Iqbal", 
        "Password": "12345", 
        "Origin Date": start, 
        "Account Type": "Current", 
        "Balance": 100, 
        "Rate": 0.1,
        "History":[
            ["Jasheer Iqbal", 100, "deposit"],
            ["Jasheer Iqbal", 35, "withdraw"],
            ["Kiran Warnholz", 30, "transfer", "Jasheer Iqbal"],
            ["Jasheer Iqbal", 18, "transfer", "Michelle Hoon"],
        ]
        },
    "Michelle Hoon": {
        "Forename": "Michelle", 
        "Surname": "Hoon", 
        "Password": "12345", 
        "Origin Date": start, 
        "Account Type": "Current", 
        "Balance": 100, 
        "Rate": 0.1,
        "History":[
            ["Michelle Hoon", 80, "deposit"],
            ["Michelle Hoon", 22.75, "withdraw"],
            ["Jasheer Iqbal", 18, "transfer", "Michelle Hoon"],
            ["Michelle Hoon", 10, "transfer", "Reon Morita"],
        ]
        },
    "Shouzheng Tu": {
        "Forename": "Shouzheng", 
        "Surname": "Tu", 
        "Password": "1984@2009", 
        "Origin Date": start, 
        "Account Type": "Savings", 
        "Balance": 100000000000000000000, 
        "Rate": 0.10,
        "History":[
            ["Shouzheng Tu", 5000, "deposit"],
            ["Shouzheng Tu", 1200, "withdraw"],
            ["Shouzheng Tu", 250, "transfer", "Johan Boudry"],
            ["Kiran Warnholz", 90, "transfer", "Shouzheng Tu"]
        ]
        },
    }

made = {}

def auth_initiate_accounts(name,inputPassword=None, internal=False):
    if name in made:
        return made[name],None
    try:
        forename,surname,password,origin_stamp,accountType,balance,interest,history = open_accounts[name].values()
    except KeyError:
        return None, "Oops...Your account does not exist please try again or create a new one"

    if not internal and inputPassword != password:
        return None,"Oops...incorrect password please try again"

    if accountType == "Current":
        account =  current_account(forename,surname,password,origin_stamp,accountType,balance,interest,history)
    else:
        account =  savings_Account(forename,surname,password,origin_stamp,accountType,balance,interest,history)
    
    made[name] = account 
    return account, None