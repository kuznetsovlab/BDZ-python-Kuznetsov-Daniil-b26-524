import asyncio
import time
import random

async def fetch_data(source_id, d, err):
    print("Запрос", source_id)
    await asyncio.sleep(d)
    if err:
        raise RuntimeError("Источник не ответил")
    return source_id, f"Данные {source_id}"

async def main():
    d = [random.uniform(1, 5) for _ in range(10)]
    e = [random.random() < 0.25 for _ in range(10)]
    for lim in (10, 4):
        times = []
        print("Лимит:", lim)
        for _ in range(3):
            sem = asyncio.Semaphore(lim)
            n = mx = 0

            async def request(i):
                nonlocal n, mx
                async with sem:
                    n += 1
                    mx = max(mx, n)
                    try:
                        return await fetch_data(i, d[i - 1], e[i - 1])
                    finally:
                        n -= 1

            t = time.perf_counter()
            r = await asyncio.gather(*(request(i) for i in range(1, 11)), return_exceptions=True)
            times.append(time.perf_counter() - t)
            a = []
            b = []
            for i, x in enumerate(r, 1):
                if isinstance(x, Exception):
                    b.append(i)
                else:
                    a.append(x)
            print("Успешные:", a)
            print("Ошибки:", b)
            print("Максимум запросов:", mx)
            assert len(a) + len(b) == 10 and mx <= lim and n == 0
            assert b == [i + 1 for i in range(10) if e[i]]
        print("Среднее время:", round(sum(times) / 3, 2))

if __name__ == "__main__":
    asyncio.run(main())
