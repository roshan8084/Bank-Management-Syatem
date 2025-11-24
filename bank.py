import json
import random
import string
from pathlib import Path


class Bank:
    database = 'bankData.json'

    def __init__(self):
        # Load database on start
        if Path(self.database).exists():
            with open(self.database, "r") as f:
                try:
                    self.data = json.load(f)
                except:
                    self.data = []
        else:
            self.data = []
            self.__update()

    #-----------------------------------------
    # Update JSON File
    #-----------------------------------------
    def __update(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    #-----------------------------------------
    # Generate Account Number
    #-----------------------------------------
    def __generate_account(self):
        a = random.choices(string.ascii_letters, k=4)
        n = random.choices(string.digits, k=5)
        s = random.choice("!@#$%^&*")
        account_id = a + n + [s]
        random.shuffle(account_id)
        return "".join(account_id)

    #-----------------------------------------
    # Create New Account
    #-----------------------------------------
    def create_account(self, info):
        # Validation
        if info["Age"] < 18:
            return False, "Age must be 18+"

        if len(str(info["Mobile No"])) != 10:
            return False, "Mobile number must be 10 digits"

        if len(str(info["Aadhaar No"])) != 12:
            return False, "Aadhaar number must be 12 digits"

        if len(str(info["Pin"])) != 4:
            return False, "PIN must be 4 digits"

        info["Account No"] = self.__generate_account()
        info["Balance"] = 0

        self.data.append(info)
        self.__update()
        return True, info

    #-----------------------------------------
    # Helper: find user
    #-----------------------------------------
    def find_user(self, acc, pin):
        for user in self.data:
            if user["Account No"] == acc and user["Pin"] == pin:
                return user
        return None

    #-----------------------------------------
    # Deposit Money
    #-----------------------------------------
    def deposit(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return False, "Invalid account or PIN"

        if amount <= 0:
            return False, "Amount must be > 0"

        user["Balance"] += amount
        self.__update()
        return True, user

    #-----------------------------------------
    # Withdraw Money
    #-----------------------------------------
    def withdraw(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return False, "Invalid account or PIN"

        if amount <= 0:
            return False, "Amount must be > 0"

        if amount > user["Balance"]:
            return False, "Insufficient balance"

        user["Balance"] -= amount
        self.__update()
        return True, user

    #-----------------------------------------
    # Show Details
    #-----------------------------------------
    def details(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return False, "Invalid account or PIN"
        return True, user

    #-----------------------------------------
    # Update Details
    #-----------------------------------------
    def update_details(self, acc, pin, newdata):
        user = self.find_user(acc, pin)
        if not user:
            return False, "Invalid account or PIN"

        non_editable = ["Age", "Aadhaar No", "Pen No", "Father Name", "Mother Name", "Address", "Account No", "Balance"]

        for k, v in newdata.items():
            if v != "" and k not in non_editable:
                user[k] = v

        self.__update()
        return True, user

    #-----------------------------------------
    # Delete Account
    #-----------------------------------------
    def delete(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return False, "Invalid account or PIN"

        self.data.remove(user)
        self.__update()
        return True, "Account deleted successfully"
