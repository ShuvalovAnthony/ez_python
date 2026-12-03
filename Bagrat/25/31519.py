from math import sqrt

def isPrime(num: int):
    if num%2 == 0:
        return False
    for i in range(3, int(sqrt(num)) + 1, 2):
        if num%i == 0:
            return False
    return True


def check(num: int):
    for i in range(2, int(sqrt(num)) + 1):
        if num%i == 0:
            if (
                (str(i).count("16") == 1) and
                (str(num//i).count("16") == 1) and
                isPrime(i) and isPrime(num//i)
            ):
                return i
    return False

limit = 5

for num in range(1_103_285_718, 10**11):
    res = check(num)

    if res:
        limit -= 1
        print(num, res)

    if not limit:
        break