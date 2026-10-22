class BankError(Exception):
    pass


class InvalidAmountError(BankError):
    pass


class InsufficientFundsError(BankError):
    pass


class AccountBlockedError(BankError):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmountError("Сумма должна быть больше нуля")

    if balance < amount:
        raise InsufficientFundsError("Не хватает денег для снятия")

    return balance - amount