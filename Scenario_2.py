import time


def log_execution_time(func):

	def wrapper(*args, **kwargs):
		start = time.perf_counter()
		result = func(*args, **kwargs)
		end = time.perf_counter()
		elapsed = end - start
		print(f"{func.__name__} took {elapsed:.6f} seconds")
		return result

	return wrapper


@log_execution_time
def calculate_sum(n):
	return sum(range(1, n + 1))


if __name__ == "__main__":
	print(calculate_sum(1000000))
