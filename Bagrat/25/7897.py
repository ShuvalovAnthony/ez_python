def check(num: int): # ?136*1
    num = str(num)

    return (
        (num[1:4] == "136") and
        (num[-1] == "1") and
        (num[0] in "13579") and
        (num[-2] in "02468")
    )


res = []


for num in range(9999991460, 0, -11071):
    if check(num):
        res.append([num, num//11071])

    if len(res) == 5:
        break


for row in res[::-1]:
    print(*row)