import threading

class BankAccount:
    def __init__(self, lock):
        self.balance = 1000
        self.lock = lock

    def get_balance(self):
        with self.lock:
            return self.balance

    def withdraw(self, amount):
        with self.lock:
            if self.balance >= amount:
                self.balance -= amount
                return True
            return False

    def withdraw_with_report(self, amount):
        with self.lock:
            ok = self.withdraw(amount)
            b = self.get_balance()
            print("Снятие:", amount, "успех:", ok, "баланс:", b)
            return b

def main():
    a = BankAccount(threading.RLock())
    assert a.withdraw_with_report(300) == 700
    a = BankAccount(threading.Lock())
    p = threading.Thread(target=a.withdraw_with_report, args=(300,), daemon=True)
    p.start()
    p.join(0.5)
    print("С обычным Lock поток завис:", p.is_alive())
    assert p.is_alive()
    print("RLock разрешает одному потоку повторно захватить блокировку.")

if __name__ == "__main__":
    main()
