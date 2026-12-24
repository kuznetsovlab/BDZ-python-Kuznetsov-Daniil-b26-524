import threading
import time

counter = 0
lock = threading.Lock()

def increment(m):
    global counter
    for i in range(100000):
        if m:
            with lock:
                a = counter
                if i % 100 == 0:
                    time.sleep(0)
                counter = a + 1
        else:
            a = counter
            if i % 100 == 0:
                time.sleep(0)
            counter = a + 1

def main():
    global counter
    for m in (False, True):
        times = []
        print("С Lock" if m else "Без Lock")
        for _ in range(3):
            counter = 0
            t = time.perf_counter()
            p = [threading.Thread(target=increment, args=(m,)) for _ in range(5)]
            for x in p:
                x.start()
            for x in p:
                x.join()
            times.append(time.perf_counter() - t)
            print("Счётчик:", counter, "ожидалось 500000")
            assert 0 < counter <= 500000
            if m:
                assert counter == 500000
        print("Среднее время:", round(sum(times) / 3, 3))
    print("Lock защищает чтение и запись счётчика. with освобождает блокировку.")

if __name__ == "__main__":
    main()
