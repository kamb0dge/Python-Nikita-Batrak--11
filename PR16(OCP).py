from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(
    Payment
):

    def pay(self, amount):
        print(
            f"Оплата карткою: {amount}"
        )


class PayPalPayment(
    Payment
):

    def pay(self, amount):
        print(
            f"Оплата PayPal: {amount}"
        )


class CryptoPayment(
    Payment
):

    def pay(self, amount):
        print(
            f"Оплата криптовалютою: {amount}"
        )


def process_payment(
    payment,
    amount
):
    payment.pay(amount)


process_payment(
    CreditCardPayment(),
    100
)

process_payment(
    PayPalPayment(),
    200
)

process_payment(
    CryptoPayment(),
    300
)