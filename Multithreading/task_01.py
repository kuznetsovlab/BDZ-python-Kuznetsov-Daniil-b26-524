import threading
import time

def task_a(t, r):
    a = time.perf_counter() - t
    print("task_a START")
    time.sleep(3)
    r["task_a"] = (a, time.perf_counter() - t)
    print("task_a END")

def task_b(t, r):
    a = time.perf_counter() - t
    print("task_b START")
    time.sleep(5)
    r["task_b"] = (a, time.perf_counter() - t)
    print("task_b END")

def main():
    for m in range(2):
        times = []
        print("Последовательно" if m == 0 else "Потоки")
        for _ in range(3):
            r = {}
            t = time.perf_counter()
            if m == 0:
                task_a(t, r)
                task_b(t, r)
            else:
                p1 = threading.Thread(target=task_a, args=(t, r))
                p2 = threading.Thread(target=task_b, args=(t, r))
                p1.start()
                p2.start()
                p1.join()
                p2.join()
            times.append(time.perf_counter() - t)
            assert len(r) == 2
            print("Задача | START | END")
            for name in ("task_a", "task_b"):
                a, b = r[name]
                print(f"{name} | {a:.2f} | {b:.2f}")
                print(" " * round(a * 3) + "[" + "=" * round((b - a) * 3) + "]")
            assert (r["task_b"][0] < r["task_a"][1]) == bool(m)
        print("Среднее время:", round(sum(times) / 3, 2))
    print("В потоках ожидание происходит одновременно.")

if __name__ == "__main__":
    main()
