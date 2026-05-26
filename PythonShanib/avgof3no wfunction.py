def calculate_average(a,b,c):
    avg=(a+b+c)/3
    return avg
num1=float(input("first number:"))
num2=float(input("second number:"))
num3=float(input("third number:"))
result=calculate_average(num1,num2,num3)
print("Average is:",result)
