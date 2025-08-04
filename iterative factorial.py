import time

def factorial_iterative(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Time analysis
n = 3
start_time = time.time()
iter_result = factorial_iterative(n)
end_time = time.time()
iter_time = end_time - start_time

print(f"Iterative Factorial of {n} = {iter_result}")
print(f"Time taken (Iterative): {iter_time:.10f} seconds")
