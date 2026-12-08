# python program to create a simple calender

# function for operations
#user input
#print result


# create functions

# function tool and add number
def add(num1,num2):
    return num1 +num2

# function tool and subtract number
def subtract(num1,num2):
    return num1 - num2

# function tool and multiply number
def multiply(num1,num2):
    return num1 * num2

# function tool and divide number
def divide(num1,num2):
    return num1 / num2


#step 2 user input
print("please select a operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. average")

select = int(input("select operation from 1,2,3,4,5:"))

number1 =int(input("enter first number: "))
number2 =int(input("enter second number: "))

# print the result
if select==1:
    print("sum of two number is:",add(number1,number2))
elif select==2:
    print("difference of two number is:",subtract(number1,number2))
elif select==3:
    print("product of two number is:",multiply(number1,number2))
elif select==4:
    print("quotient of two number is:",divide(number1,number2))
elif select==5:
    print("average of two number is:",(number1+number2)/2)
else:
    print("invalid operation")