import threading
import time

class BankAccount:
    def __init__(self, balance, m):
        self.balance = balance
        self.lock = threading.Lock()
        self.m = m
        self.log = []

    def op(self, a):
        b = self.balance
        ok = b + a >= 0
        if ok:
            if not self.m:
                time.sleep(0.002)
            self.balance = b + a
        self.log.append((a, ok))
        print(a, "успех" if ok else "отказ", self.balance)
        return ok

    def withdraw(self, amount):
        if self.m:
            with self.lock:
                return self.op(-amount)
        return self.op(-amount)

    def deposit(self, amount):
        if self.m:
            with self.lock:
                return self.op(amount)
        return self.op(amount)

def main():
    for m in (False, True):
        print("С Lock" if m else "Без Lock")
        a = BankAccount(10000, m)
        p = []
        for n, s, fn in [(5, 500, a.deposit), (10, 700, a.withdraw), (5, 300, a.withdraw)]:
            for _ in range(n):
                p.append(threading.Thread(target=fn, args=(s,)))
        for x in p:
            x.start()
        for x in p:
            x.join()
        n = sum(ok for _, ok in a.log)
        b = 10000 + sum(s for s, ok in a.log if ok)
        print("Начальный баланс: 10000")
        print("Успешно:", n, "отказов:", 20 - n)
        print("Баланс:", a.balance, "по журналу:", b)
        assert len(a.log) == 20
        if m:
            assert a.balance == b and a.balance >= 0
    print("Без Lock возможна потеря изменений баланса.")

if __name__ == "__main__":
    main()
