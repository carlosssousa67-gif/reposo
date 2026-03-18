def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        print(a, end=" ")
        a, b = b, a + b

n_termos = int(input("N (>= 2): "))
fibonacci(n_termos)