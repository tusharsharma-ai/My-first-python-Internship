def generate_Fibonacci(n):
    if n<=0:
        print("Please enter a positive integer grater than 0.")
        return
    elif n ==1:
        print("Fibonacci sequence up to 1 term:")
        print([0])
        return
    fib_sequence = [0,1]
    while len(fib_sequence) <n:
        next_term = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_term)
    print(f"Fibonacci sequence upto {n} terms:")
    print(fib_sequence)
try:
    num_terms = int(input("Enter the number of terms :"))
    generate_Fibonacci(num_terms)
except ValueError:
    print("Invalid input, Please enter a valid integer.")