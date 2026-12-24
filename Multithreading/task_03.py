import threading
import time

counter = 0
lock = threading.Lock()

def increment(m):
    global counter
    for i in range(100000):
        if m:
            a = counter
            if i % 100 == 0:
                time.sleep(0)
            counter = a + 1
        else:
            counter += 1

def main():
    global counter
    for m in (False, True):
        times = []
        print("С задержкой" if m else "Без задержки")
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
        print("Среднее время:", round(sum(times) / 3, 3))
    print("Критическая секция: чтение, изменение и запись счётчика. Потоки могут потерять обновления.")

if __name__ == "__main__":
    main()
