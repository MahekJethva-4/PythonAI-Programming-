num=int(input("Enter A Number : "));
total = 0

while num > 0:
    total += num % 10  
    num = num // 10    

print("Sum of digits:", total)
