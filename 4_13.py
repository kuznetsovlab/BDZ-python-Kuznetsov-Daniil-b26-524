import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()


    def __exit__(self, exc_type, exc, tb):
        duration = time.perf_counter()- self.start
        print(duration)

from contextlib import contextmanager

@contextmanager
def timer():
    start = time.perf_counter()
    yield
    print(f"duration: {time.perf_counter()- start}")

