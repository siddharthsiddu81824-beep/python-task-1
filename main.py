from abc import ABC, abstractmethod

# Abstract Class
class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass

    def display_message(self):
        print("Payment Processing Started")


# UPI Class
class UPI(Payment):

    def process_payment(self, amount):
        charge = amount * 0.02
        total = amount + charge

        print("\nUPI Payment")
        print("Transaction Charge:", charge)
        print("Final Payment Amount:", total)


# CreditCard Class
class CreditCard(Payment):

    def process_payment(self, amount):
        charge = amount * 0.05
        total = amount + charge

        print("\nCredit Card Payment")
        print("Transaction Charge:", charge)
        print("Final Payment Amount:", total)


# NetBanking Class
class NetBanking(Payment):

    def process_payment(self, amount):
        charge = 0
        total = amount + charge

        print("\nNet Banking Payment")
        print("Transaction Charge:", charge)
        print("Final Payment Amount:", total)


# Creating Objects
upi = UPI()
card = CreditCard()
net = NetBanking()

amount = 1000

# Calling Methods
upi.display_message()
upi.process_payment(amount)

card.display_message()
card.process_payment(amount)

net.display_message()
net.process_payment(amount)