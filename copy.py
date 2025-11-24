import json
import random
import string
from pathlib import Path


class Bank:
    database = "bankData.json"
    data = []

    # Load database
    try:
        if Path(database).exists():
            with open(database) as f:
                data = json.loads(f.read())
        else:
            print("\nNo existing database found. Creating new.")
    except Exception as err:
        print(f"\nAn exception occurred: {err}")

    # Save database
    @classmethod
    def __update(cls):
        with open(cls.database, "w") as f:
            f.write(json.dumps(cls.data, indent=4))

    # Account number generator
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=4)
        num = random.choices(string.digits, k=5)
        spchar = random.choices("!@#$%^&*", k=1)
        account = alpha + num + spchar
        random.shuffle(account)
        return "".join(account)

    # CREATE ACCOUNT
    def createaccount(self):
        info = {
            "Name": input("\nPlease tell your Name :- "),
            "Age": int(input("Please tell your Age :- ")),
            "Mobile No": input("Please tell your Mobile Number :- "),
            "Email": input("Please tell your Email :- "),
            "Aadhaar No": input("Please tell your Aadhaar Number :- "),
            "Pen No": input("Please tell your Pen Number :- "),
            "Father Name": input("Please tell your Father Name :- "),
            "Mother Name": input("Please tell your Mother Name :- "),
            "Address": input("Please tell your Address :- "),
            "Pin": input("Please tell your 4 Number Pin :- "),
            "Account No": Bank.__accountgenerate(),
            "Balance": 0
        }

        # Validations
        if info["Age"] < 18:
            print("\nYou are under 18, cannot create account.")
            return

        if len(info["Mobile No"]) != 10:
            print("\nInvalid Mobile Number.")
            return

        if len(info["Aadhaar No"]) != 12:
            print("\nInvalid Aadhaar Number.")
            return

        if len(info["Pen No"]) != 10:
            print("\nInvalid PAN Number.")
            return

        if len(info["Pin"]) != 4:
            print("\nInvalid PIN.")
            return

        # Convert to int where required
        info["Mobile No"] = int(info["Mobile No"])
        info["Aadhaar No"] = int(info["Aadhaar No"])
        info["Pin"] = int(info["Pin"])

        print("\n\n****** ACCOUNT CREATED SUCCESSFULLY *****\n")
        for k, v in info.items():
            print(f"{k} : {v}")

        Bank.data.append(info)
        Bank.__update()

    # DEPOSIT MONEY
    def depositemoney(self):
        name = input("\nPlease tell your Name :- ")
        accnumber = input("Please tell your Account Number :- ")
        pin = int(input("Please tell your Pin :- "))

        userdata = [i for i in Bank.data if i["Account No"] == accnumber and i["Pin"] == pin]

        if not userdata:
            print("\nNo account found.")
            return

        userdata = userdata[0]

        amount = int(input("\nHow much Amount you want to Deposit :- "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        userdata["Balance"] += amount
        Bank.__update()

        print(f"\n***** {name.upper()} AMOUNT DEPOSITED SUCCESSFULLY *****")
        print(f"Name: {userdata['Name']}")
        print(f"Account Number: {userdata['Account No']}")
        print(f"Total Balance: {userdata['Balance']}")

    # WITHDRAW MONEY
    def withdrowmoney(self):
        name = input("\nPlease tell your Name :- ")
        accnumber = input("Please tell your Account Number :- ")
        pin = int(input("Please tell your Pin :- "))

        userdata = [i for i in Bank.data if i["Account No"] == accnumber and i["Pin"] == pin]

        if not userdata:
            print("\nNo account found.")
            return

        userdata = userdata[0]

        amount = int(input("\nHow much Amount you want to Withdraw :- "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        if amount > userdata["Balance"]:
            print("Insufficient Balance.")
            return

        userdata["Balance"] -= amount
        Bank.__update()

        print(f"\n***** {name.upper()} AMOUNT WITHDRAWN SUCCESSFULLY *****")
        print(f"Name: {userdata['Name']}")
        print(f"Account Number: {userdata['Account No']}")
        print(f"Remaining Balance: {userdata['Balance']}")

    # SHOW DETAILS
    def detailshow(self):
        accnumber = input("Please tell your Account Number :- ")
        pin = int(input("Please tell your Pin :- "))

        userdata = [i for i in Bank.data if i["Account No"] == accnumber and i["Pin"] == pin]

        if not userdata:
            print("\nNo account found.")
            return

        userdata = userdata[0]

        print("\n***** ACCOUNT DETAILS *****\n")
        for k, v in userdata.items():
            print(f"{k} : {v}")

    # UPDATE DETAILS
    def updatdetails(self):
        accnumber = input("Please tell your Account Number :- ")
        pin = int(input("Please tell your Pin :- "))

        userdata = [i for i in Bank.data if i["Account No"] == accnumber and i["Pin"] == pin]

        if not userdata:
            print("\nNo account found.")
            return

        userdata = userdata[0]

        print("\n(Leave blank to skip)")

        newname = input("New Name: ")
        newmobile = input("New Mobile No: ")
        newemail = input("New Email: ")
        newpin = input("New 4-digit PIN: ")

        if newname:
            userdata["Name"] = newname

        if newmobile:
            userdata["Mobile No"] = int(newmobile)

        if newemail:
            userdata["Email"] = newemail

        if newpin:
            userdata["Pin"] = int(newpin)

        Bank.__update()

        print("\n***** DETAILS UPDATED SUCCESSFULLY *****")

    # DELETE ACCOUNT
    def delete(self):
        accnumber = input("Please tell your Account Number :- ")
        pin = int(input("Please tell your Pin :- "))

        userdata = [i for i in Bank.data if i["Account No"] == accnumber and i["Pin"] == pin]

        if not userdata:
            print("\nNo account found.")
            return

        confirm = input("Press Y to confirm delete: ")

        if confirm.lower() != "y":
            print("\nAccount deletion cancelled.")
            return

        Bank.data.remove(userdata[0])
        Bank.__update()

        print("\n***** ACCOUNT DELETED SUCCESSFULLY *****")


# MAIN DRIVER
user = Bank()

print("\n===== WELCOME TO BANK MANAGEMENT SYSTEM =====")
print("1. Create Account")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Show Details")
print("5. Update Details")
print("6. Delete Account")

check = int(input("\nEnter your choice :- "))

if check == 1:
    user.createaccount()
elif check == 2:
    user.depositemoney()
elif check == 3:
    user.withdrowmoney()
elif check == 4:
    user.detailshow()
elif check == 5:
    user.updatdetails()
elif check == 6:
    user.delete()
else:
    print("Invalid choice.")

