import time

def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial_recursive(n - 1)

# Define the number
n = 10

# Time analysis
start_time = time.time()
rec_result = factorial_recursive(n)
end_time = time.time()
rec_time = end_time - start_time

print(f"Recursive Factorial of {n} = {rec_result}")
print(f"Time taken (Recursive): {rec_time:.10f} seconds")
