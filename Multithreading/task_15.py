import asyncio
import time

async def task_a(t, r):
    a = time.perf_counter() - t
    print("task_a START")
    await asyncio.sleep(3)
    r["task_a"] = (a, time.perf_counter() - t)
    print("task_a END")

async def task_b(t, r):
    a = time.perf_counter() - t
    print("task_b START")
    await asyncio.sleep(5)
    r["task_b"] = (a, time.perf_counter() - t)
    print("task_b END")

async def main():
    for m in (False, True):
        times = []
        print("Конкурентно" if m else "Последовательно")
        for _ in range(3):
            r = {}
            t = time.perf_counter()
            if m:
                await asyncio.gather(task_a(t, r), task_b(t, r))
            else:
                await task_a(t, r)
                await task_b(t, r)
            times.append(time.perf_counter() - t)
            for name in ("task_a", "task_b"):
                a, b = r[name]
                print(name, " " * round(a * 3) + "[" + "=" * round((b - a) * 3) + "]", round(a, 2), round(b, 2))
            assert (r["task_b"][0] < r["task_a"][1]) == m
        print("Среднее время:", round(sum(times) / 3, 2))
    print("Как в задаче 1: примерно 8 и 5 секунд. Корутины переключаются при ожидании, а не считают параллельно.")

if __name__ == "__main__":
    asyncio.run(main())
