import asyncio
import multiprocessing as mp
import threading
import time

def calculate(number):
    s = 0
    for _ in range(3):
        for i in range(1, number + 1):
            s += i * i + i * i * i
    return s

def worker(i, n, q):
    q.put((i, calculate(n)))

async def coro(n):
    return calculate(n)

async def run(arr):
    return await asyncio.gather(*(coro(n) for n in arr))

def main():
    arr = [350000, 450000, 550000, 650000]
    exp = [3 * (n * (n + 1) * (2 * n + 1) // 6 + (n * (n + 1) // 2) ** 2) for n in arr]
    for m in range(4):
        times = []
        print(["Последовательно", "threading", "multiprocessing", "asyncio"][m])
        for _ in range(3):
            t = time.perf_counter()
            if m == 0:
                r = [calculate(n) for n in arr]
            elif m == 1:
                r = [None] * 4

                def work(i):
                    r[i] = calculate(arr[i])

                p = [threading.Thread(target=work, args=(i,)) for i in range(4)]
                for x in p:
                    x.start()
                for x in p:
                    x.join()
            elif m == 2:
                q = mp.Queue()
                p = [mp.Process(target=worker, args=(i, n, q)) for i, n in enumerate(arr)]
                for x in p:
                    x.start()
                a = [q.get(timeout=60) for _ in p]
                for x in p:
                    x.join()
                    assert x.exitcode == 0
                q.close()
                q.join_thread()
                r = [x for _, x in sorted(a)]
            else:
                r = asyncio.run(run(arr))
            times.append(time.perf_counter() - t)
            assert r == exp
        print(r)
        print("Среднее время:", round(sum(times) / 3, 4))
    print("Для CPU-bound обычно подходят процессы. В обычном CPython GIL ограничивает потоки, а asyncio не распараллеливает вычисления.")

if __name__ == "__main__":
    main()
