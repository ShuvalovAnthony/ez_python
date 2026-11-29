from itertools import product
index=1
count=0

digits = '0123456789ABC'
nechetnie = digits[1::2]

def check(num: str):
    k = 0
    for nechet in nechetnie:
        k += num.count(nechet)
    if k != 3:
        return False

    for nechet in nechetnie:
        if nechet*3 in num: 
            return True

    return False
    


for num in product(sorted(digits), repeat=6):
    num=''.join(num)
    if num[0] != "0" and check(num):
        count+=1
    index+=1
print(count)