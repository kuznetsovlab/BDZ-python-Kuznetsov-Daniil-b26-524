import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor

def main():
    names = ["Последовательно", "threading", "ThreadPoolExecutor", "asyncio"]
    res = []
    for m in range(4):
        times = []
        for _ in range(3):
            r = [None] * 10
            t = time.perf_counter()

            def worker(i):
                a = time.perf_counter() - t
                time.sleep(2)
                r[i] = (a, time.perf_counter() - t)

            async def aworker(i):
                a = time.perf_counter() - t
                await asyncio.sleep(2)
                r[i] = (a, time.perf_counter() - t)

            async def run():
                await asyncio.gather(*(aworker(i) for i in range(10)))

            if m == 0:
                for i in range(10):
                    worker(i)
            elif m == 1:
                p = [threading.Thread(target=worker, args=(i,)) for i in range(10)]
                for x in p:
                    x.start()
                for x in p:
                    x.join()
            elif m == 2:
                with ThreadPoolExecutor(max_workers=4) as pool:
                    list(pool.map(worker, range(10)))
            else:
                asyncio.run(run())
            times.append(time.perf_counter() - t)
            assert all(x is not None for x in r)
            print(names[m])
            for i, (a, b) in enumerate(r, 1):
                print(f"{i:2} {a:.2f} - {b:.2f}", " " * round(a * 3) + "[" + "=" * round((b - a) * 3) + "]")
            assert (r[1][0] < r[0][1]) == (m != 0)
        res.append(sum(times) / 3)
    print("Способ | Среднее время")
    for name, a in zip(names, res):
        print(name, "|", round(a, 2))
    print("Последовательный подход прост. Потоки подходят для блокирующих операций, пул ограничивает их число, asyncio удобен для асинхронного I/O.")

if __name__ == "__main__":
    main()
