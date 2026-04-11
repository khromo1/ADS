from collections import deque

# bank account
class BankAccount:
    def __init__(self, accountNum, username, balance):
        self.accountNum = accountNum
        self.username = username
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            return True
        return False

    def __str__(self):
        return f"Account number: {self.accountNum}, Username: {self.username}, Balance: {self.balance}"


# node for linked list
class Node:
    def __init__(self, account):
        self.account = account
        self.next = None


# linked list for accs
class AccountLinkedList:
    def __init__(self):
        self.head = None

    def addAcc(self, account):
        newNode = Node(account)

        if self.head is None:
            self.head = newNode
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = newNode

    def displayAccs(self):
        if self.head is None:
            print("No accounts were found")
            return

        print("Accounts list:")
        current = self.head
        i = 1
        while current:
            print(f"{i}. {current.account}")
            current = current.next
            i += 1

    def findByName(self, username):
        current = self.head
        while current:
            if current.account.username.lower() == username.lower():
                return current.account
            current = current.next
        return None

    def usernameExists(self, username):
        return self.findByName(username) is not None


# global data structures
accounts = AccountLinkedList()
transactionHistory = []
billQueue = deque()
accountRequests = deque()


# preload accounts
accounts.addAcc(BankAccount("1001", "Temirlan", 6700000))
accounts.addAcc(BankAccount("1002", "Moldir", 69000000))


# array
def showArrayAccs():
    print("Array accounts:")
    arrayAccs = [
        BankAccount("2001", "Sanzhar", 0),
        BankAccount("2002", "Nurkhat", 100),
        BankAccount("2003", "Akarys", 300)
    ]

    for acc in arrayAccs:
        print(acc)


# helpers
def getInt(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Enter a valid number")


def getFloat(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Enter a valid amount")


# add, display, search
def addAcc():
    accountNum = input("Enter account number: ")
    username = input("Enter username: ")

    if accounts.usernameExists(username):
        print("Username already exists")
        return

    balance = getFloat("Enter initial balance: ")
    newAcc = BankAccount(accountNum, username, balance)
    accounts.addAcc(newAcc)
    print("Account added")


def display():
    accounts.displayAccs()


def search():
    username = input("Enter username you want to find: ")
    acc = accounts.findByName(username)

    if acc:
        print("Account found:")
        print(acc)
    else:
        print("Account was not found")


# deposit, withdraw
def depositMoney():
    username = input("Enter username: ")
    acc = accounts.findByName(username)

    if not acc:
        print("Account does not exist")
        return

    amount = getFloat("Enter deposit amount: ")

    if acc.deposit(amount):
        transactionHistory.append(f"Deposit {amount} to {username}")
        print("Deposit successful")
        print(f"Current balance: {acc.balance}")
    else:
        print("Invalid deposit amount")


def withdrawMoney():
    username = input("Enter username: ")
    acc = accounts.findByName(username)

    if not acc:
        print("Account does not exist")
        return

    amount = getFloat("Enter withdraw amount: ")

    if acc.withdraw(amount):
        transactionHistory.append(f"Withdraw {amount} from {username}")
        print("Withdraw successful")
        print(f"Current balance: {acc.balance}")
    else:
        print("Not enough money on balance or invalid amount")


# stack
def transactionMenu():
    while True:
        print("\nTransaction History:")
        print("1 - last transaction")
        print("2 - undo last transaction")
        print("3 - all transactions")
        print("4 - back")

        choice = getInt("Choose: ")

        if choice == 1:
            if transactionHistory:
                print("Last transaction:", transactionHistory[-1])
            else:
                print("No transactions")

        elif choice == 2:
            if transactionHistory:
                removed = transactionHistory.pop()
                print(removed, "removed")
            else:
                print("No transaction")

        elif choice == 3:
            if transactionHistory:
                print("All transactions:")
                for t in transactionHistory:
                    print(t)
            else:
                print("No transactions")

        elif choice == 4:
            return

        else:
            print("Invalid choice")


# bill payment queue
def addBill():
    bill = input("Enter bill name: ")
    billQueue.append(bill)
    transactionHistory.append(f"Bill payment added: {bill}")
    print("Added:", bill)


def processBillPayment():
    if billQueue:
        bill = billQueue.popleft()
        print("Processing:", bill)
    else:
        print("No bills in queue")


def displayBillQueue():
    if billQueue:
        print("Bills queue:")
        for bill in billQueue:
            print(bill)
    else:
        print("Bill queue is empty")


# acc opening queue
def submitAccRequest():
    accountNum = input("Enter new account number: ")
    username = input("Enter username: ")

    if accounts.usernameExists(username):
        print("Username already exists")
        return

    balance = getFloat("Enter initial balance: ")

    request = BankAccount(accountNum, username, balance)
    accountRequests.append(request)

    print("Account request submitted")


def processAccRequest():
    if accountRequests:
        approved = accountRequests.popleft()
        accounts.addAcc(approved)
        print(f"Processed and added account: {approved.username}")
    else:
        print("No pending account requests")


def displayPendingRequests():
    if accountRequests:
        print("Pending account requests:")
        for acc in accountRequests:
            print(acc)
    else:
        print("No pending account requests")


# ATM
def balanceEnquiry():
    username = input("Enter username: ")
    acc = accounts.findByName(username)

    if acc:
        print(f"Balance: {acc.balance}")
    else:
        print("Account not found")


# bank menu
def bankMenu():
    while True:
        print("\nBank Menu:")
        print("1 - add account")
        print("2 - display all accounts")
        print("3 - search account")
        print("4 - deposit")
        print("5 - withdraw")
        print("6 - add bill payment")
        print("7 - submit account request")
        print("8 - transaction history")
        print("9 - back")

        choice = getInt("Choose: ")

        if choice == 1:
            addAcc()
        elif choice == 2:
            display()
        elif choice == 3:
            search()
        elif choice == 4:
            depositMoney()
        elif choice == 5:
            withdrawMoney()
        elif choice == 6:
            addBill()
        elif choice == 7:
            submitAccRequest()
        elif choice == 8:
            transactionMenu()
        elif choice == 9:
            return
        else:
            print("Invalid choice")


# ATM menu
def atmMenu():
    while True:
        print("\nATM Menu:")
        print("1 - balance enquiry")
        print("2 - withdraw")
        print("3 - back")

        choice = getInt("Choose: ")

        if choice == 1:
            balanceEnquiry()
        elif choice == 2:
            withdrawMoney()
        elif choice == 3:
            return
        else:
            print("Invalid choice")


# admin menu
def adminMenu():
    while True:
        print("\nAdmin Menu:")
        print("1 - view pending account requests")
        print("2 - process next account request")
        print("3 - view bill queue")
        print("4 - process next bill payment")
        print("5 - back")

        choice = getInt("Choose: ")

        if choice == 1:
            displayPendingRequests()
        elif choice == 2:
            processAccRequest()
        elif choice == 3:
            displayBillQueue()
        elif choice == 4:
            processBillPayment()
        elif choice == 5:
            return
        else:
            print("Invalid choice")


# main
def main():
    showArrayAccs()

    while True:
        print("\nMini Banking System:")
        print("1 - enter bank")
        print("2 - enter ATM")
        print("3 - admin area")
        print("4 - exit")

        choice = getInt("Choose: ")

        if choice == 1:
            bankMenu()
        elif choice == 2:
            atmMenu()
        elif choice == 3:
            adminMenu()
        elif choice == 4:
            print("Exiting...")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
        