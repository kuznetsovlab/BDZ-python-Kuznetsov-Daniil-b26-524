import threading
import time
import random
from concurrent.futures import ThreadPoolExecutor

def main():
    d = [random.uniform(0.1, 0.3) for _ in range(10)]
    for m in range(3):
        times = []
        print(["Последовательно", "Потоки", "Пул из 3 потоков"][m])
        for _ in range(3):
            lock = threading.Lock()
            n = mx = 0
            r = [None] * 10

            def download(i):
                nonlocal n, mx
                with lock:
                    n += 1
                    mx = max(mx, n)
                t = time.perf_counter()
                name = f"file_{i + 1}.dat"
                print(name, "начало")
                time.sleep(d[i])
                r[i] = (name, time.perf_counter() - t)
                print(name, "конец")
                with lock:
                    n -= 1
                return r[i]

            t = time.perf_counter()
            if m == 0:
                for i in range(10):
                    download(i)
            elif m == 1:
                p = [threading.Thread(target=download, args=(i,)) for i in range(10)]
                for x in p:
                    x.start()
                for x in p:
                    x.join()
            else:
                with ThreadPoolExecutor(max_workers=3) as pool:
                    list(pool.map(download, range(10)))
            times.append(time.perf_counter() - t)
            assert all(x is not None for x in r)
            assert mx <= [1, 10, 3][m]
            for name, a in r:
                print(name, round(a, 3))
            print("Максимум загрузок:", mx)
        print("Среднее время:", round(sum(times) / 3, 3))
    print("Пул ограничивает число работающих потоков.")

if __name__ == "__main__":
    main()
