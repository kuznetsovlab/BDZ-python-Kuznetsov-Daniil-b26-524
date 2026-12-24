import asyncio
import time

async def worker_a(m, r, t):
    a = time.perf_counter() - t
    print("a START")
    if m:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    r["a"] = (a, time.perf_counter() - t)
    print("a END")

async def worker_b(m, r, t):
    a = time.perf_counter() - t
    print("b START")
    if m:
        time.sleep(3)
    else:
        await asyncio.sleep(3)
    r["b"] = (a, time.perf_counter() - t)
    print("b END")

async def main():
    for m in (True, False):
        times = []
        print("time.sleep" if m else "asyncio.sleep")
        for _ in range(3):
            r = {}
            t = time.perf_counter()
            await asyncio.gather(worker_a(m, r, t), worker_b(m, r, t))
            times.append(time.perf_counter() - t)
            assert (r["b"][0] < r["a"][1]) == (not m)
            print(r)
        print("Среднее время:", round(sum(times) / 3, 2))
    print("time.sleep блокирует событийный цикл, asyncio.sleep позволяет переключаться между корутинами.")

if __name__ == "__main__":
    asyncio.run(main())
