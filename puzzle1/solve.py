import numpy as np

LENGTH = 10

MAX = 500

secret_list = [np.random.randint(1, MAX) for i in range(LENGTH)]

print("Secret List:", secret_list)

def ask(my_list):
    return np.dot(secret_list, my_list)

# --------------MY SOLUTION--------------

ml1 = [1 for i in range(LENGTH)]

q1 = ask(ml1)

ml2 = [int(q1)**i for i in range(LENGTH)]

q2 = ask(ml2)

print("First List:", ml1)

print("First Answer:", q1)

print("Second List:", ml2)

print("Second Answer:", q2)

def recover_list(big_num, base, length):
    recovered = []
    
    temp = int(big_num)
    base = int(base)
    
    for _ in range(length):
        digit = temp % base
        recovered.append(digit)
        temp //= base
        
    return recovered

recovered = recover_list(q2, q1, LENGTH)

print(recovered)

print(recovered == secret_list)