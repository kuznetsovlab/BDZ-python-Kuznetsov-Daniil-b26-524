import asyncio

async def worker(number):
    print(number, "выполняется")
    try:
        await asyncio.sleep(10)
    except asyncio.CancelledError:
        print(number, "отменена")
        raise
    print(number, "завершена")

async def main():
    p = []
    for i in range(1, 6):
        p.append(asyncio.create_task(worker(i)))
        print(i, "создана")
    await asyncio.sleep(3)
    p[0].cancel()
    p[1].cancel()
    await asyncio.gather(*p, return_exceptions=True)
    for i, x in enumerate(p):
        assert x.done() and x.cancelled() == (i < 2)
    print("cancel() вызывает CancelledError в корутине при ожидании.")

if __name__ == "__main__":
    asyncio.run(main())
