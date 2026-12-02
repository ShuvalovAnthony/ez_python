def isPrime(num: int):
    for i in range(2, int(num**0.5) + 1):
        if num%i == 0:
            return False

    return True


def m(num: int):
    dels = set()

    for i in range(2, int(num**0.5) + 1):
        if num%i == 0:
            # i      num//i
            if isPrime(i): dels.add(i)
            if isPrime(num//i): dels.add(num//i)

    if not dels:
        return 0, 0

    return (min(dels) + max(dels)), len(dels)


limit = 5

for num in range(7_800_001, 10**10):
    res, kolvo_del = m(num)
    
    if res%100 == 63 and res%kolvo_del == 0:
        print(num, res)
        limit -= 1

    if not limit:
        break
