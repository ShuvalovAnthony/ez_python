# from itertools import product

# for x in range(10):
#     for y in range(10):
#         print(x, y)
#         if y == 8:
#             break


# for x, y in product(range(10), repeat=2):
#     print(x, y)
#     if y == 8:
#         break




for a in range(1000):
    flag = True

    for x in range(1000):
        for y in range(1000):
            if not (
                (x + y <= 22) or (y <= x - 6) or (y >= a)
            ):
                flag = False

    if flag:
        print(a)