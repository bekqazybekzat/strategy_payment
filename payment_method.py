class PayPalPayment:
    def pay(self, amount):
        print("PayPal payment " + str(amount) + "$")

class CreditCardPayment:
    def pay(self, amount):
        print("Credit Card payment " + str(amount) + "$")

class CryptoPayment:
    def pay(self, amount):
        print("Crypto payment " + str(amount) + "$")

class PaymentProcessor:
    def __init__(self):
        self.strategy = None
    def set_strategy(self, strategy):
        self.strategy = strategy
    def process_payment(self, amount):
        self.strategy.pay(amount)

processor = PaymentProcessor()

print("Test 1: PayPal")
processor.set_strategy(PayPalPayment())
processor.process_payment(100)

print("Test 2: Credit Card")
processor.set_strategy(CreditCardPayment())
processor.process_payment(200)

print("Test 3: Crypto")
processor.set_strategy(CryptoPayment())
processor.process_payment(300)


# 1. Why is Strategy Pattern better than if/else?
# Because it avoids many if/else statements and makes the code easier to extend and maintain.

# 2. What if we add Apple Pay?
# We just create a new class ApplePayPayment without changing existing code.

# 3. Which SOLID principle?
# Open/Closed Principle. We should not modify code, just extend it.

# 4. What if we remove Strategy Pattern?
# We would need to use many if/else statements and modify code every time we add a new payment method.