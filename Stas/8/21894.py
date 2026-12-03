from itertools import product



def check(num: str):
    for i in "2468":
        num = num.replace(i, "0")

    for i in "3579":
        num = num.replace(i, "1")

    return ("00" not in num) and ("11" not in num)



count = 0

for num in product("0123456789", repeat=4):
    num = ''.join(num)

    if (
        (num[0] != "0") and
        (len(num) == len(set(num))) and
        check(num)
    ):
        count += 1


print(count)