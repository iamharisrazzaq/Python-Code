print("enter the first number")
a = int(input())

print("enter the second number")
b = int(input())

print("Enter 1 for addition:")
print("Enter 2 for subtraction:")
print("Enter 3 for multiplication:")
print("Enter 4 for division:")
print("Enter 5 for percentage:")
print("Enter 6 for floor division:")
print("Enter 7 for power:")
print("Enter 8 for modulous:")

value = int(input())

if value == 1:
    print("Result:", a + b)
    
elif value == 2:
    print("Result:", a - b)
    
elif value == 3:
    print("Result:", a * b)
    
elif value == 4:
    print("Result:", a / b)
    
elif value == 5:
    print("Result:", (a / b) * 100)
    
elif value == 6:
    print("Result:", a // b)
    
elif value == 7:
    print("Result:", a ** b)

elif value == 8:
    print("Result:", a % b)
                
else:
    print("Invalid input")