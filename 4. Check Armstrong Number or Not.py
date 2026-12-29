num = int(input("Enter a number: "))
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total = total + (digit * digit * digit)
    temp = temp // 10

if num == total:
    print(num, "is an Armstrong Number")
else:
    print(num, "is NOT an Armstrong Number")