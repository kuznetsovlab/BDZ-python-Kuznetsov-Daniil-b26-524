from contextlib import contextmanager

@contextmanager
def log_operation(filename, operation):
    with open(filename, "a") as file:
        file.write(f"START: {operation}")

    try:
        yield

    except Exception:
        file.write(f"ERROR: {operation}")
        raise

    else:
        file.write(f"END: {operation}")