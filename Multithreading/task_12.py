import time
from concurrent.futures import ProcessPoolExecutor

def simulate(a):
    n, k = a
    for _ in range(1000):
        k += k * (n - k) // (20 * n)
    return k

def main():
    for n in (4, 40, 400):
        arr = [(2000 + i * 100, 30 + i % 20) for i in range(n)]
        exp = [simulate(a) for a in arr]
        print("Городов:", n)
        for m in (False, True):
            times = []
            for _ in range(3):
                t = time.perf_counter()
                if m:
                    with ProcessPoolExecutor(max_workers=4) as pool:
                        r = list(pool.map(simulate, arr))
                else:
                    r = [simulate(a) for a in arr]
                times.append(time.perf_counter() - t)
                assert r == exp
                assert all(k <= x <= a for (a, k), x in zip(arr, r))
            print("Параллельно" if m else "Последовательно", round(sum(times) / 3, 4))
            print("Первые результаты:", r[:5])
    print("Учебная модель без выздоровления. Чем больше городов, тем больше работы.")

if __name__ == "__main__":
    main()
