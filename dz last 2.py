num=int(input('Enter number: '))
n1 = num % 10
n2 = num % 100 // 10
n3 = num % 1000 // 100
n4 = num % 10000 // 1000
n5 = num % 100000 // 10000
result = n1 * 10000 + n2 * 1000 + n3 * 100 + n4 * 10 + n5
print(result)