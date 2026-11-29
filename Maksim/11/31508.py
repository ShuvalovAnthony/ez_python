from math import log2, ceil, floor


for x in range(1, 100): # x - мощность (кол-во знаков) алфавита
    bit_per_symb = ceil(log2(x))
    bit_per_seriinik = 157*bit_per_symb
    byte_per_seriinik = ceil(bit_per_seriinik/8)

    if byte_per_seriinik*12_450 <= 950*1024:
        print(x)
    