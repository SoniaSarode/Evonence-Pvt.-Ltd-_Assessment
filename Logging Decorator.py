import time

def log_execution_time(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time of {func.__name__}: {end - start:.4f} seconds")
        return result
    return wrapper


@log_execution_time
def calculate_sum(n):
    return sum(range(1, n+1))

print("Sum:", calculate_sum(1000000))
