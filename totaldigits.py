number=int(input("Enter a number."))
sum=0
while number>0:
    unit=number%10
    sum=unit+sum
    number=number//10
print(sum)