q=int(input("Enter a number"))
w=0
r=q
while r>0:
    e=r%10
    w=w+e**3
    r=r//10
if w==q:
    print("The number is an armstrong number.")
else:
    print("The number is not an armstrong number.")

