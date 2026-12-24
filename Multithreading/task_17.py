import asyncio
import time
import random

async def main():
    d = [random.uniform(1, 4) for _ in range(15)]
    for lim in (1, 3, 5, 15):
        times = []
        print("Лимит:", lim)
        for _ in range(3):
            sem = asyncio.Semaphore(lim)
            n = mx = 0

            async def process_order(i):
                nonlocal n, mx
                async with sem:
                    n += 1
                    mx = max(mx, n)
                    print("Заказ", i, "активных:", n)
                    try:
                        await asyncio.sleep(d[i - 1])
                        return i, "обработан"
                    finally:
                        n -= 1

            t = time.perf_counter()
            r = await asyncio.gather(*(process_order(i) for i in range(1, 16)))
            times.append(time.perf_counter() - t)
            print("Максимум:", mx)
            assert mx <= lim and n == 0
            assert r == [(i, "обработан") for i in range(1, 16)]
        print("Среднее время:", round(sum(times) / 3, 2))
    print("Семафор ограничивает количество одновременно работающих задач.")

if __name__ == "__main__":
    asyncio.run(main())
