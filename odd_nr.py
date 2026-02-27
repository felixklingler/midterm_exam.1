import random

random_numbers = []

for i in range(10):
    random_numbers.append(random.randint(1, 100))

for i in range(len(random_numbers)):

    if random_numbers[i] % 2 == 1: # if the random nr is odd -- any random number % 2 will always == 1
        random_numbers[i] = -random_numbers[i]

    else: # if the random number is even
        random_numbers[i] = random_numbers[i] * 2

print(random_numbers)


