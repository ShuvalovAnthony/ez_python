answer=[]
for n in range (1, 10**7):
    n_2=bin(n)[2:]

    if n%5 == 0:
        n_2+=bin(5)[2:]
    else:
        n_2 += "1"

    if int(n_2, 2)%7 == 0:
        n_2+=bin(7)[2:]
    else:
        n_2+='1'

    r=int(n_2, 2)

    if r < 1_855_663:
        print(n)
