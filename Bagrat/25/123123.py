from time import time

start = time()

def m(num):
    for i in range(2, int(num**0.5) + 1):
        if num%i == 0:
            return i + num//i
    return False


limit = 5


for num in range(700_001, 10**8):
    res = m(num)
    if res and res%10 == 8:
        limit -= 1
        print(num, res)

    if limit == 0:
        break

print(time() - start)

# def square(num):
#     return num**2

# nums = [1, 2, 3, 4, 5]

# print(list(map(square, nums)))


# print([i**2 for i in nums])