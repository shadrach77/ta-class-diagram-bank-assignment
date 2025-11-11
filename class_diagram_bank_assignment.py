class Account:
    def __init__(self, init_balance):
        self.balance = init_balance

    def getBalance(self):
        return self.balance

    def deposit(self, amt):
        if amt >= 0:
            self.balance += amt
            return True
        return False

    def withdraw(self, amt):
        if amt > 0 and self.balance >= amt:
            self.balance -= amt
            return True
        return False


class Customer:
    def __init__(self, f, l):
        self.firstName = f
        self.lastName = l
        self.account = None

    def getFirstName(self):
        return self.firstName

    def getLastName(self):
        return self.lastName

    def getAccount(self):
        return self.account

    def setAccount(self, acct):
        self.account = acct


class Bank:
    def __init__(self, bName):
        self.bankName = bName
        self.customers = []
        self.numberOfCustomers = 0

    def addCustomer(self, f, l):
        customer = Customer(f, l)
        self.customers.append(customer)
        self.numberOfCustomers += 1

    def getNumOfCustomers(self):
        return self.numberOfCustomers

    def getCustomer(self, index):
        return self.customers[index]
  