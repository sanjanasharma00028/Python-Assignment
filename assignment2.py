#Q1.
num1=input("Enter first number:")
num2=input("Enter second number:")
sum=int(num1)+int(num2)
print(sum)

#Q2.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print(a+b)
print(a-b)
print(a*b)
print(a/b)

#Q3.
length=int(input("Enter the length of a rectangle:"))
width=int(input("Enter the width of a rectangle:"))
area=length*width
print(area)

#Q4.
P=int(input("Enter the principal amount:"))
R=int(input("Enter the rate of interest:"))
T=int(input("Enter the time:"))
SI=P*R*T/100
print("Simple Interest:",SI)

#Q5.
num=int(input("Enter the number: "))
if num%2==0:
    print("The number is Even")
else:
    print("The number is Odd")

#Q6.
num=int(input("Enter the number:"))
con=float(num)
print(num,type(num))
print(con,type(con))

#Q7.
subject1=int(input("Enter the marks:"))
subject2=int(input("Enter the marks:"))
subject3=int(input("Enter the marks:"))
total_marks=subject1+subject2+subject3
print("Total marks:",total_marks)
average=(subject1+subject2+subject3)/3
print("Average:",average)

#Q8.
C=float(input("Enter the temperature in Celsius:"))
F=(C*9/5)+32
print("Temperature in Fahrenheit:",F)

#Q9.
a=10
b=3.4
c="Hello"
d=False
e=5+3j
print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))
print(e,type(e))

#Q10.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print(a==b)
print(a<b)
print(a>b)
print(a!=b)

#Q11.
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
print("Before swapping:")
print(a)
print(b)
temp=a
a=b
b=temp
print("After swapping:")
print(a)
print(b)

#Q12.
seconds=int(input("Enter time in seconds:"))
minutes=seconds//60
remaining_seconds=seconds%60
print("Minutes:",minutes)
print("Remaining seconds:",remaining_seconds)