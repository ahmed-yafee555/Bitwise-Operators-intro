def ones_zeroes(n):
    count_1 = 0
    count_0 = 0
    
    while(n > 0):
        if n & 1 == 1:
            count_1 += 1
        elif n & 1 == 0:
            count_0 += 1
        n >>= 1
    return (count_1, count_0)

num = int(input("Enter an integer: "))

print(f"In {num} the number of ones are ==> {ones_zeroes(num)[0]} And the number of zeroes are ==> {ones_zeroes(num)[1]}")