def number_sequence(n):
    for i in range(1,n+1):
        yield i

limit=int(input('Enter The Limit:'))

print('sequence')
for num in number_sequence(limit):
    print(num)
