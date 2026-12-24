import multiprocessing as mp
import time

def withdraw(b, lock, q):
    n = 0
    for _ in range(100):
        if lock is None:
            a = b.value
            if a >= 100:
                time.sleep(0)
                b.value = a - 100
                n += 1
        else:
            with lock:
                if b.value >= 100:
                    b.value -= 100
                    n += 1
    q.put(n)

def main():
    for m in (False, True):
        times = []
        print("С Lock" if m else "Без Lock")
        for _ in range(3):
            b = mp.Value("i", 100000, lock=False)
            lock = mp.Lock() if m else None
            q = mp.Queue()
            p = [mp.Process(target=withdraw, args=(b, lock, q)) for _ in range(10)]
            t = time.perf_counter()
            for x in p:
                x.start()
            n = sum(q.get(timeout=30) for _ in p)
            for x in p:
                x.join()
                assert x.exitcode == 0
            q.close()
            q.join_thread()
            times.append(time.perf_counter() - t)
            a = 100000 - n * 100
            print("Успехов:", n, "отказов:", 1000 - n)
            print("Баланс:", b.value, "ожидалось:", a)
            assert b.value >= 0
            if m:
                assert n == 1000 and b.value == a == 0
        print("Среднее время:", round(sum(times) / 3, 4))
    print("Без блокировки процессы могут потерять изменения баланса.")

if __name__ == "__main__":
    main()
