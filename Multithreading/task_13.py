import multiprocessing as mp
import random

def calc(a):
    return sum(a), sum(a) / len(a), min(a), max(a)

def client(c):
    a = [random.randint(1, 1000) for _ in range(100)]
    c.send(a)
    r = c.recv()
    assert r == calc(a)
    print("Pipe:", r)
    c.close()

def server(c):
    a = c.recv()
    c.send(calc(a))
    c.close()

def client_q(q1, q2):
    a = [random.randint(1, 1000) for _ in range(100)]
    q1.put(a)
    r = q2.get(timeout=10)
    assert r == calc(a)
    print("Queue:", r)

def server_q(q1, q2):
    a = q1.get(timeout=10)
    q2.put(calc(a))

def main():
    c1, c2 = mp.Pipe()
    p = [mp.Process(target=client, args=(c1,)), mp.Process(target=server, args=(c2,))]
    for x in p:
        x.start()
    c1.close()
    c2.close()
    for x in p:
        x.join()
        assert x.exitcode == 0
    q1 = mp.Queue()
    q2 = mp.Queue()
    p = [mp.Process(target=client_q, args=(q1, q2)), mp.Process(target=server_q, args=(q1, q2))]
    for x in p:
        x.start()
    for x in p:
        x.join()
        assert x.exitcode == 0
    for q in (q1, q2):
        q.close()
        q.join_thread()
    print("Pipe: два конца канала. Queue: очереди запросов и ответов.")

if __name__ == "__main__":
    main()
