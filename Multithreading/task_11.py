import math
import multiprocessing as mp
import time
from concurrent.futures import ProcessPoolExecutor

def calculate_factorial(number):
    return math.factorial(number)

def worker(i, n, q):
    try:
        q.put((i, calculate_factorial(n)))
    except Exception as e:
        q.put((i, str(e)))

def main():
    arr = list(range(100, 120))
    exp = [math.prod(range(1, n + 1)) for n in arr]
    for m in range(3):
        times = []
        print(["Последовательно", "20 процессов", "Пул из 4 процессов"][m])
        try:
            for _ in range(3):
                t = time.perf_counter()
                if m == 0:
                    r = [calculate_factorial(n) for n in arr]
                elif m == 1:
                    q = mp.Queue()
                    p = [mp.Process(target=worker, args=(i, n, q)) for i, n in enumerate(arr)]
                    for x in p:
                        x.start()
                    r = [q.get(timeout=60) for _ in p]
                    for x in p:
                        x.join()
                        assert x.exitcode == 0
                    q.close()
                    q.join_thread()
                    r = [a for _, a in sorted(r)]
                    if any(isinstance(a, str) for a in r):
                        raise ValueError("Ошибка в процессе")
                else:
                    with ProcessPoolExecutor(max_workers=4) as pool:
                        r = list(pool.map(calculate_factorial, arr))
                times.append(time.perf_counter() - t)
                assert r == exp
            for n, a in zip(arr, r):
                print(f"{n}! = {a}")
            print("Среднее время:", round(sum(times) / 3, 5))
        except Exception as e:
            print("Ошибка:", e)
    print("Пул использует процессы повторно.")

if __name__ == "__main__":
    main()
