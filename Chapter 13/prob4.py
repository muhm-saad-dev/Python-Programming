def divisible5(n):
    if (n%5 == 0):
        return True
    return False

a = [32, 6565 ,78575 ,98981, 32325 ,15154, 89985, 6451235]

f = list(filter(divisible5, a))

print(f)