num = int(input("Enter the number :"))
digit_sum = 0
while num > 0:
    digit = num % 10
    digit_sum += digit
    num //= 10
print("sum = ",digit_sum)
