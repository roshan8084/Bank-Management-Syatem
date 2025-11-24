import streamlit as st
from bank import Bank

bank = Bank()

st.title("🏦 BANKA - Banking System")
menu = ["Create Account", "Deposit", "Withdraw", "View Details", "Update Details", "Delete Account"]
choice = st.sidebar.selectbox("Menu", menu)


#----------------------------------------
# Create Account
#----------------------------------------
if choice == "Create Account":
    st.subheader("Create New Bank Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    mob = st.text_input("Mobile Number")
    email = st.text_input("Email")
    aadhaar = st.text_input("Aadhaar Number")
    pancard = st.text_input("PAN Number")
    father = st.text_input("Father Name")
    mother = st.text_input("Mother Name")
    addr = st.text_area("Address")
    pin = st.text_input("4 digit PIN", type="password")

    if st.button("Create Account"):
        info = {
            "Name": name,
            "Age": age,
            "Mobile No": int(mob),
            "Email": email,
            "Aadhaar No": int(aadhaar),
            "Pen No": pancard,
            "Father Name": father,
            "Mother Name": mother,
            "Address": addr,
            "Pin": int(pin)
        }

        status, result = bank.create_account(info)
        if status:
            st.success("Account Created Successfully!")
            st.json(result)
        else:
            st.error(result)



#----------------------------------------
# Deposit Money
#----------------------------------------
elif choice == "Deposit":
    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        status, result = bank.deposit(acc, int(pin), amt)
        if status:
            st.success("Amount Deposited")
            st.json(result)
        else:
            st.error(result)



#----------------------------------------
# Withdraw Money
#----------------------------------------
elif choice == "Withdraw":
    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amt = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        status, result = bank.withdraw(acc, int(pin), amt)
        if status:
            st.success("Withdrawal Successful")
            st.json(result)
        else:
            st.error(result)



#----------------------------------------
# View Details
#----------------------------------------
elif choice == "View Details":
    st.subheader("View Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("View"):
        status, result = bank.details(acc, int(pin))
        if status:
            st.json(result)
        else:
            st.error(result)



#----------------------------------------
# Update Details
#----------------------------------------
elif choice == "Update Details":
    st.subheader("Update Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    name = st.text_input("New Name")
    mob = st.text_input("New Mobile Number")
    email = st.text_input("New Email")
    new_pin = st.text_input("New PIN")

    if st.button("Update"):
        newdata = {
            "Name": name,
            "Mobile No": mob,
            "Email": email,
            "Pin": new_pin
        }

        status, result = bank.update_details(acc, int(pin), newdata)
        if status:
            st.success("Details Updated")
            st.json(result)
        else:
            st.error(result)



#----------------------------------------
# Delete Account
#----------------------------------------
elif choice == "Delete Account":
    st.subheader("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):
        status, result = bank.delete(acc, int(pin))
        if status:
            st.success(result)
        else:
            st.error(result)
