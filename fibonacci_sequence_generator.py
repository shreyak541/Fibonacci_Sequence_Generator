def fibonacci_sequence_generator(n):
    sequence = []
    a , b = 0 , 1
    for i in range(n):
        sequence.append(a)
        a , b = b , a + b
    return sequence

print("                Fibonacci Sequence Generator                ")
print("------------------------------------------------------------")

n = int(input("\nEnter how many fibonacci series numbers do you want?: "))
print("Lucas Sequence: ",fibonacci_sequence_generator(n))