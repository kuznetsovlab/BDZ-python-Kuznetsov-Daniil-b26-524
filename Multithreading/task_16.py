import asyncio
import time
import random

async def process_order(order_id, d, a, b):
    a.append(order_id)
    print("Начат заказ", order_id)
    await asyncio.sleep(d)
    b.append(order_id)
    print("Завершён заказ", order_id)
    return order_id, "обработан"

async def main():
    d = [random.uniform(1, 4) for _ in range(10)]
    for m in (False, True):
        times = []
        print("Конкурентно" if m else "Последовательно")
        for _ in range(3):
            a = []
            b = []
            t = time.perf_counter()
            if m:
                r = await asyncio.gather(*(process_order(i, d[i - 1], a, b) for i in range(1, 11)))
            else:
                r = []
                for i in range(1, 11):
                    r.append(await process_order(i, d[i - 1], a, b))
            times.append(time.perf_counter() - t)
            print("Результаты:", r)
            print("Порядок старта:", a, "порядок завершения:", b)
            assert sorted(a) == sorted(b) == list(range(1, 11))
            assert r == [(i, "обработан") for i in range(1, 11)]
        print("Среднее время:", round(sum(times) / 3, 2))
    print("Порядок завершения зависит от задержки каждого заказа.")

if __name__ == "__main__":
    asyncio.run(main())
