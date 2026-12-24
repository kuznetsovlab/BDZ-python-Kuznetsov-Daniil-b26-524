import multiprocessing as mp
import time
import random


def process_chunk(data):
    return min(data), max(data), sum(data)

def worker(i, a, q):
    q.put((i, process_chunk(a)))

def main():
    a = random.choices(range(-1000, 1001), k=10000000)
    exp = process_chunk(a)
    arr = [a[i:i + 2500000] for i in range(0, len(a), 2500000)]
    del a
    times = []
    for m in (False, True):
        s = []
        print("Процессы" if m else "Последовательно")
        for _ in range(3):
            t = time.perf_counter()
            if m:
                q = mp.Queue()
                p = [mp.Process(target=worker, args=(i, a, q)) for i, a in enumerate(arr)]
                for x in p:
                    x.start()
                r = [q.get(timeout=60) for _ in p]
                for x in p:
                    x.join()
                    assert x.exitcode == 0
                q.close()
                q.join_thread()
                r = [a for _, a in sorted(r)]
            else:
                r = [process_chunk(a) for a in arr]
            r = (min(a[0] for a in r), max(a[1] for a in r), sum(a[2] for a in r))
            s.append(time.perf_counter() - t)
            assert r == exp
        times.append(sum(s) / 3)
        print("Минимум, максимум, сумма:", r)
        print("Среднее время:", round(times[-1], 4))
    print("Ускорение:", round(times[0] / times[1], 3))
    print("Создание процессов и передача данных требуют дополнительного времени.")

if __name__ == "__main__":
    main()
