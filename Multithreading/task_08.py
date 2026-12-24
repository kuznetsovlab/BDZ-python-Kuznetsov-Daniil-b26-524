import threading
import time
from queue import Queue

def main():
    q = Queue()
    r = Queue()

    def produce(n):
        for i, name in enumerate(["книга", "тетрадь", "ручка"], 1):
            q.put((n * 100 + i, name, i))

    def consume():
        while True:
            a = q.get()
            try:
                if a is None:
                    break
                time.sleep(0.1)
                print("Обработан заказ:", a)
                r.put(a[0])
            finally:
                q.task_done()

    p = [threading.Thread(target=produce, args=(i,)) for i in (1, 2)]
    c = [threading.Thread(target=consume) for _ in range(3)]
    for x in c + p:
        x.start()
    for x in p:
        x.join()
    for _ in c:
        q.put(None)
    q.join()
    for x in c:
        x.join()
    assert sorted(r.get_nowait() for _ in range(6)) == [101, 102, 103, 201, 202, 203]
    assert r.empty()
    print("Queue безопасно передаёт заказы между потоками.")

if __name__ == "__main__":
    main()
